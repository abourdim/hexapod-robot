// Hexapod 6-servo walker - firmware for hexapod_controller rev B (ESP32-C3 Super Mini)
//
// Board:   ESP32C3 Dev Module, "USB CDC On Boot: Enabled"  (Arduino-ESP32 core 3.x)
// Control: join Wi-Fi "Hexapod-xxxx" (password below) and open http://192.168.4.1
//          or use the serial monitor at 115200: w/s/a/d = walk, space = stop, c = centre all servos.
//
// Gait (see mechanical/BUILD.md): the four corner legs swing fore/aft; the two middle legs rock up/down.
// Pushing one middle leg down tilts the body and lifts the corner feet on that side, which then swing
// forward while the corner feet on the other side push back.
//
// Angles: every joint angle is in degrees about that servo's own output shaft, counter-clockwise
// when looking at the horn. 0 = the neutral pose the horns were fitted in (servo centred, 1500 us).

#include <WiFi.h>
#include <WebServer.h>
#include <Preferences.h>

// ---------------- board version ----------------
// 0 = hexapod_controller (one 18650, IP5306 charger and 5 V boost, servo rail switch)
// 1 = hexapod_controller_2s (two 18650 in series, LM2596 5 V, no charger): set it here or with -DBOARD_2S=1
#ifndef BOARD_2S
#define BOARD_2S 0
#endif
// hexapod_controller_2s_neo (the 2-cell board with NeoPixels): set only this one, or use -DNEOPIXELS=1
#ifndef NEOPIXELS
#define NEOPIXELS 0
#endif
#if NEOPIXELS
#undef BOARD_2S
#define BOARD_2S 1
#define NEO_PIN 20                            // data pin (the 1-cell board's IP5306 KEY pin)
#define NEO_SERVOS 6
#define NEO_RING_DEG -90.0f                  // where LED2 sits on the ring
#include "neopixels.h"
#endif

// ---------------- user settings ----------------
const char *AP_PASSWORD = "robot1234";       // at least 8 characters
const float US_PER_DEG = 2000.0f / 180.0f;   // SG90: about 500-2500 us over 180 deg
const float GAIT_PERIOD_S = 2.0f;            // one full step cycle
const float CORNER_AMP = 22.0f;              // corner swing, +/- degrees
const float MID_AMP = 20.0f;                 // middle leg rock, +/- degrees
#if BOARD_2S
const float VBAT_STOP = 6.8f;                // 2 x 18650: cut servo pulses below 3.4 V per cell (no protection IC)
const float VBAT_WARN = 7.2f;
const float VBAT_RATIO = 3.0f;               // VBAT / 3
#else
const float VBAT_STOP = 3.4f;                // one 18650: cut servo power below this (the DW01A cuts at 2.5 V)
const float VBAT_WARN = 3.6f;
const float VBAT_RATIO = 2.0f;               // VBAT / 2
#endif
const uint32_t LOW_SLEEP_MS = 30000;        // after the cutoff, show the warning this long, then deep sleep

// ---------------- board pins (hexapod_controller rev B) ----------------
enum { FL, ML, RL, FR, MR, RR, NSERVO };
const char *NAMES[NSERVO] = {"S1 front-left", "S2 middle-left", "S3 rear-left",
                             "S4 front-right", "S5 middle-right", "S6 rear-right"};
const int SERVO_PIN[NSERVO] = {5, 6, 7, 0, 1, 21};  // S1..S6
const int PIN_SERVO_EN = 10;                        // high = servo rail switch (Q3) on
const int PIN_VBAT = 4;                             // VBAT / 2 (2s board: VBAT / 3)
const int PIN_BOOST_SENSE = 3;                      // IP5306 5 V output x 68/168 (about 2.1 V when the boost runs)
const int PIN_IP_KEY = 20;                          // high 150 ms: Q5 pulls the IP5306 KEY low = short press
const int PIN_LED = 8;                              // Super Mini blue LED, active low

// Geometry signs from the CAD (mechanical/src/robots.py, robot_3d/cad/robots.json):
// a positive angle x CORNER_FWD moves that corner foot forward; x MID_DOWN pushes that middle foot down.
const float CORNER_FWD[NSERVO] = {+1, 0, +1, -1, 0, -1};
const float MID_DOWN[NSERVO] = {0, -1, 0, 0, -1, 0};

// ---------------- state ----------------
Preferences prefs;
WebServer server(80);
float trim[NSERVO];          // per-servo trim, degrees (saved)
bool reversed = false;       // flip if your servos turn the other way (saved)
float cmdV = 0, cmdW = 0;    // forward speed and turn, -1..1
float speedScale = 0.7f;
bool walking = false, powered = false, lowBatt = false;
int testServo = -1;          // calibration: nudge one servo forward
float phase = 0, vbat = 0, angle[NSERVO];
float servoDeg[NSERVO];      // each servo's last angle from its centre, without trim

void writeServo(int i, float deg) {
  servoDeg[i] = deg;
  deg = constrain(deg + trim[i], -80.0f, 80.0f);
  angle[i] = deg;
  float us = 1500.0f + (reversed ? -deg : deg) * US_PER_DEG;
  // 2-cell board: no servo rail switch, so "servos off" means no pulses (the servos go limp)
  ledcWrite(SERVO_PIN[i], (BOARD_2S && !powered) ? 0 : (uint32_t)(us * 16384.0f / 20000.0f));   // 50 Hz, 14-bit
}

// The IP5306 turns its 5 V boost off after 32 s below about 45 mA (servos off, or idle). A short KEY
// press turns it back on. Two presses within 1 s would turn it off, so presses are at least 2 s apart
// and only made when the 5 V output is measured off.
#if BOARD_2S
// 2-cell board: the LM2596 runs whenever SW1 is ON, so there is no boost to wake. SERVO_EN, BST_SENSE and
// IP_KEY are not connected there.
bool boostOn() { return true; }
bool wakeBoost() { return true; }
#else
float readBoost() {
  uint32_t mv = 0;
  for (int i = 0; i < 4; i++) mv += analogReadMilliVolts(PIN_BOOST_SENSE);
  return mv / 4.0f / 1000.0f * 168.0f / 68.0f;
}

bool boostOn() { return readBoost() > 4.0f; }

bool wakeBoost() {
  static uint32_t lastPress = 0;
  if (boostOn()) return true;
  if (lastPress && millis() - lastPress < 2000) return false;
  lastPress = millis();
  digitalWrite(PIN_IP_KEY, HIGH);   // Q5 on: KEY low
  delay(150);
  digitalWrite(PIN_IP_KEY, LOW);    // released: the IP5306 pulls KEY up itself
  for (int i = 0; i < 20; i++) { delay(25); if (boostOn()) return true; }
  return false;
}
#endif

void servoPower(bool on) {
  if (on && !wakeBoost()) Serial.println("5 V boost did not start (IP5306): servos stay off.");
  powered = on && boostOn();
  digitalWrite(PIN_SERVO_EN, powered ? HIGH : LOW);
}

float readBattery() {
  uint32_t mv = 0;
  for (int i = 0; i < 8; i++) mv += analogReadMilliVolts(PIN_VBAT);
  return mv / 8.0f / 1000.0f * VBAT_RATIO;
}

// One gait step: corners follow cos, middles follow sin (90 deg ahead), so a side is lifted
// exactly while its corners swing forward.
void gait(float dt) {
  float v = constrain(cmdV, -1.0f, 1.0f), w = constrain(cmdW, -1.0f, 1.0f);
  float left = constrain(v - w, -1.0f, 1.0f), right = constrain(v + w, -1.0f, 1.0f);
  bool moving = walking && (fabsf(left) > 0.05f || fabsf(right) > 0.05f);
  if (moving) phase += dt / GAIT_PERIOD_S * 2.0f * PI * (0.4f + 0.6f * speedScale);
  else phase = 0;   // stand still in the neutral pose
  float c = cosf(phase), s = sinf(phase), k = moving ? 1.0f : 0.0f;
  float pose[NSERVO];
  pose[FL] = CORNER_FWD[FL] * -CORNER_AMP * c * left * k;
  pose[RL] = CORNER_FWD[RL] * -CORNER_AMP * c * left * k;
  pose[FR] = CORNER_FWD[FR] * CORNER_AMP * c * right * k;
  pose[RR] = CORNER_FWD[RR] * CORNER_AMP * c * right * k;
  pose[ML] = MID_DOWN[ML] * MID_AMP * s * k;
  pose[MR] = MID_DOWN[MR] * MID_AMP * -s * k;
  for (int i = 0; i < NSERVO; i++) {
    float a = pose[i];
    if (testServo == i) a = (CORNER_FWD[i] != 0 ? CORNER_FWD[i] : MID_DOWN[i]) * 15.0f;
    writeServo(i, a);
  }
}

// ---------------- web page ----------------
const char PAGE[] PROGMEM = R"HTML(<!doctype html><html><head><meta name=viewport content="width=device-width,initial-scale=1">
<title>Hexapod</title><style>
body{font-family:system-ui,sans-serif;margin:16px;background:#f3f1ec;color:#1b1b1b;max-width:520px}
h1{font-size:22px;margin:0 0 8px}.pad{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}
button{font-size:18px;padding:16px 0;border-radius:14px;border:1px solid #1b1b1b;background:#fff}
button.go{background:#ffd400;border-color:#ffd400}button.stop{background:#1b1b1b;color:#fff}
.row{display:flex;gap:8px;align-items:center;margin:8px 0}.row>*{flex:1}small{color:#666}
fieldset{border:1px solid #ccc;border-radius:12px;margin:14px 0}select,input{font-size:16px}
</style></head><body><h1>Hexapod</h1><div id=st>...</div>
<div class=pad><span></span><button class=go onclick="m(1,0)">&#9650;</button><span></span>
<button class=go onclick="m(0,1)">&#10226;</button><button class=stop onclick="m(0,0)">STOP</button><button class=go onclick="m(0,-1)">&#10227;</button>
<span></span><button class=go onclick="m(-1,0)">&#9660;</button><span></span></div>
<div class=row><span>Speed</span><input type=range min=0 max=100 value=70 onchange="q('speed?v='+this.value)"></div>
%LIGHTS%<div class=row><button onclick="q('power?on=1')">Servos on</button><button onclick="q('power?on=0')">Servos off</button></div>
<fieldset><legend>Calibration</legend>
<small>1. "Centre all": every servo goes to its trimmed centre. Fit the horns in the neutral pose there
(corner legs 40&deg; from straight out, middle feet level with the corner feet).<br>
2. "Test": the chosen leg should move forward (corners) or push its foot down (middle legs).
If it moves the other way, press "Flip direction" once.</small>
<div class=row><button onclick="q('center')">Centre all</button><button onclick="q('flip')">Flip direction</button></div>
<div class=row><select id=sv>%OPTS%</select><button onclick="q('test?s='+sv.value)">Test</button></div>
<div class=row><span>Trim</span><input id=tr type=range min=-30 max=30 step=0.5 value=0 oninput="tv.textContent=this.value"
 onchange="q('trim?s='+sv.value+'&d='+this.value)"><b id=tv>0</b></div>
<div class=row><button onclick="q('save')">Save trims</button></div></fieldset>
<script>
function q(u){fetch('/'+u).then(r=>r.text()).then(t=>st.textContent=t)}
function m(v,w){q('move?v='+v+'&w='+w)}
sv.onchange=()=>fetch('/trimget?s='+sv.value).then(r=>r.text()).then(t=>{tr.value=t;tv.textContent=t});
setInterval(()=>q('status'),2000);q('status');
</script></body></html>)HTML";

String status() {
  char b[200];
  snprintf(b, sizeof b, "Battery %.2f V%s | servos %s | %s | direction %s", vbat,
           lowBatt ? " LOW - servos off" : (vbat < VBAT_WARN ? " (charge soon)" : ""),
           powered ? "on" : "off", walking ? "walking" : "standing", reversed ? "flipped" : "normal");
  return String(b);
}

int argServo() { return constrain(server.arg("s").toInt(), 0, NSERVO - 1); }

void setupWeb() {
  server.on("/", [] {
    String p = FPSTR(PAGE), o;
    for (int i = 0; i < NSERVO; i++) o += "<option value=" + String(i) + ">" + NAMES[i] + "</option>";
    p.replace("%OPTS%", o);
#if NEOPIXELS
    p.replace("%LIGHTS%", "<div class=row><span>Lights</span><input type=range min=0 max=100 value=" + String(lroundf(neoLevel * 100)) +
              " onchange=\"q('light?v='+this.value)\"></div>");
#else
    p.replace("%LIGHTS%", "");
#endif
    server.send(200, "text/html", p);
  });
  server.on("/status", [] { server.send(200, "text/plain", status()); });
  server.on("/move", [] {
    cmdV = server.arg("v").toFloat(); cmdW = server.arg("w").toFloat();
    walking = (cmdV != 0 || cmdW != 0); testServo = -1;
    if (walking && !lowBatt) servoPower(true);
    server.send(200, "text/plain", status());
  });
  server.on("/speed", [] { speedScale = constrain(server.arg("v").toInt(), 0, 100) / 100.0f; server.send(200, "text/plain", status()); });
  server.on("/power", [] { servoPower(server.arg("on") == "1" && !lowBatt); server.send(200, "text/plain", status()); });
  server.on("/center", [] { walking = false; testServo = -1; if (!lowBatt) servoPower(true); server.send(200, "text/plain", "All servos at centre + trim. " + status()); });
  server.on("/flip", [] { reversed = !reversed; prefs.putBool("rev", reversed); server.send(200, "text/plain", status()); });
  server.on("/test", [] { walking = false; testServo = argServo(); if (!lowBatt) servoPower(true); server.send(200, "text/plain", String("Testing ") + NAMES[testServo]); });
  server.on("/trim", [] { int i = argServo(); trim[i] = constrain(server.arg("d").toFloat(), -30.0f, 30.0f); server.send(200, "text/plain", String(NAMES[i]) + " trim " + String(trim[i], 1)); });
  server.on("/trimget", [] { server.send(200, "text/plain", String(trim[argServo()], 1)); });
  server.on("/save", [] { prefs.putBytes("trim", trim, sizeof trim); server.send(200, "text/plain", "Trims saved. " + status()); });
#if NEOPIXELS
  server.on("/light", [] {
    neoLevel = constrain(server.arg("v").toInt(), 0, 100) / 100.0f; prefs.putFloat("light", neoLevel);
    server.send(200, "text/plain", status());
  });
#endif
  server.begin();
}

void serialControl() {
  while (Serial.available()) {
    char ch = Serial.read();
    walking = true; testServo = -1;
    switch (ch) {
      case 'w': cmdV = 1; cmdW = 0; break;
      case 's': cmdV = -1; cmdW = 0; break;
      case 'a': cmdV = 0; cmdW = 1; break;
      case 'd': cmdV = 0; cmdW = -1; break;
      case 'c': walking = false; break;
      case ' ': walking = false; cmdV = cmdW = 0; break;
      default: continue;
    }
    if (!lowBatt) servoPower(true);
    Serial.println(status());
  }
}

void setup() {
  pinMode(PIN_SERVO_EN, OUTPUT);
  pinMode(PIN_IP_KEY, OUTPUT); digitalWrite(PIN_IP_KEY, LOW);      // NeoPixel board: data line low
  servoPower(false);                       // servos stay unpowered until asked
  pinMode(PIN_LED, OUTPUT); digitalWrite(PIN_LED, HIGH);
  Serial.begin(115200);
  analogSetPinAttenuation(PIN_VBAT, ADC_11db);
  analogSetPinAttenuation(PIN_BOOST_SENSE, ADC_11db);
  prefs.begin("hexapod", false);
  for (int i = 0; i < NSERVO; i++) trim[i] = 0;
  prefs.getBytes("trim", trim, sizeof trim);
  reversed = prefs.getBool("rev", false);
#if NEOPIXELS
  neoLevel = prefs.getFloat("light", 0.5f);
  if (!neoBegin()) Serial.println("NeoPixel driver did not start: LEDs stay off.");
#endif
  for (int i = 0; i < NSERVO; i++) {
    ledcAttach(SERVO_PIN[i], 50, 14);      // the C3 has exactly 6 LEDC channels: one per servo
    writeServo(i, 0);
  }
  char ssid[20];
  snprintf(ssid, sizeof ssid, "Hexapod-%04X", (uint16_t)(ESP.getEfuseMac() >> 32));
  WiFi.softAP(ssid, AP_PASSWORD);
  WiFi.setTxPower(WIFI_POWER_8_5dBm);      // Super Mini clones are often unstable at full power
  setupWeb();
  vbat = readBattery();
  Serial.printf("\n%s ready: join Wi-Fi %s, open http://192.168.4.1\n", ssid, ssid);
}

void loop() {
  static uint32_t last = millis(), lastBatt = 0, lastBlink = 0, lowSince = 0;
  server.handleClient();
  serialControl();
  uint32_t now = millis();
  if (now - lastBatt > 500) {
    lastBatt = now;
    vbat = 0.8f * vbat + 0.2f * readBattery();
    if (vbat > 2.5f && vbat < VBAT_STOP && !lowBatt) {   // >2.5 V: ignore a missing cell
      lowBatt = true; walking = false; servoPower(false); lowSince = now;
      Serial.println(BOARD_2S ? "Battery low: servos off. Switch SW1 off and charge the cells."
                              : "Battery low: servos off. Plug in USB-C to charge.");
    }
    // servos on but the IP5306 dropped its boost (light load while standing still): press KEY again
    if (powered && !lowBatt && !boostOn() && !wakeBoost()) Serial.println("5 V boost off, retrying");
    // Staying awake (~45 mA) would run the cell down to the DW01A's 2.5 V cutoff, which is hard on it. Deep sleep
    // instead; SERVO_EN's pull-down keeps the servo rail off. Charge over USB-C, then press RESET to wake.
    if (lowBatt && now - lowSince > LOW_SLEEP_MS) {
      // 2-cell board: the LM2596 stays on (no pulses, so the servos are limp) and still drains the cells: switch off
      Serial.println(BOARD_2S ? "Battery low: sleeping. Switch SW1 off now and charge the cells."
                              : "Battery low: sleeping. Charge over USB-C, then press RESET.");
      Serial.flush();
      WiFi.mode(WIFI_OFF);
      digitalWrite(PIN_LED, HIGH);                        // LED off
#if NEOPIXELS
      neoSleep();
#endif
      esp_deep_sleep_start();
    }
  }
  if (now - last >= 20) {                  // 50 Hz control loop
    gait((now - last) / 1000.0f);
    last = now;
  }
#if NEOPIXELS
  static uint32_t lastNeo = 0;
  if (now - lastNeo >= 33) {                // 30 frames a second
    lastNeo = now;
    neoRender({lowBatt, false, vbat < VBAT_WARN, powered, walking, cmdV, cmdW,
               (vbat - VBAT_STOP) / (8.2f - VBAT_STOP), testServo, servoDeg}, now);
    neoShow();
  }
#endif
  if (now - lastBlink > (lowBatt ? 150 : (walking ? 400 : 1500))) {
    lastBlink = now;
    digitalWrite(PIN_LED, !digitalRead(PIN_LED));
  }
}

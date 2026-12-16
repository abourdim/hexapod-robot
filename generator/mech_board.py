# Mechanical (no-circuit) PCB from a FreeCAD panel outline JSON: Edge.Cuts, mouse-bite NPTH holes, optional
# bare-copper solder pads, silk text and lines; then Gerbers, drill, zip and renders. Used by hex_legs_board.py
# and hex_plates_board.py.
import json, os, glob, subprocess, zipfile, pcbnew
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def build(dirname, outline):
    D = os.path.join(ROOT, dirname); N = dirname
    g = json.load(open(os.path.join(D, outline)))
    OX, OY = 100.0 - g['origin'][0], 100.0 + g['origin'][1]
    P = lambda x, y: pcbnew.VECTOR2I(pcbnew.FromMM(OX + x), pcbnew.FromMM(OY - y))
    b = pcbnew.BOARD()
    ds = b.GetDesignSettings()
    ds.SetBoardThickness(pcbnew.FromMM(g['thickness'])); ds.SetCopperLayerCount(2)
    ds.m_CopperEdgeClearance = pcbnew.FromMM(0.3)

    for e in g['edges']:
        s = pcbnew.PCB_SHAPE(b); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(pcbnew.FromMM(0.1))
        if e['t'] == 'line':
            s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*e['a'])); s.SetEnd(P(*e['b']))
        elif e['t'] == 'circle':
            s.SetShape(pcbnew.SHAPE_T_CIRCLE); s.SetCenter(P(*e['c'])); s.SetEnd(P(e['c'][0] + e['r'], e['c'][1]))
        else:
            s.SetShape(pcbnew.SHAPE_T_ARC); s.SetArcGeometry(P(*e['a']), P(*e['m']), P(*e['b']))
        b.Add(s)

    def footprint(ref):
        fp = pcbnew.FOOTPRINT(b); fp.SetReference(ref); fp.SetValue(ref); fp.SetPosition(P(0, 0))
        fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_BOARD_ONLY)
        fp.Reference().SetVisible(False); fp.Value().SetVisible(False); b.Add(fp); return fp

    fp = footprint('MB1')                      # mouse bites
    d = pcbnew.FromMM(g['bite_d'])
    for x, y in g['bites']:
        pad = pcbnew.PAD(fp); pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(pcbnew.VECTOR2I(d, d)); pad.SetDrillSize(pcbnew.VECTOR2I(d, d))
        pad.SetLayerSet(pad.UnplatedHoleMask()); fp.Add(pad); pad.SetPosition(P(x, y))

    fp = footprint('J1') if g['pads'] else None    # solder-joint pads (bare copper, no net)
    for i, q in enumerate(g['pads']):
        pad = pcbnew.PAD(fp); pad.SetNumber(str(i + 1)); pad.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
        pad.SetShape(pcbnew.PAD_SHAPE_RECT)
        pad.SetSize(pcbnew.VECTOR2I(pcbnew.FromMM(q['w']), pcbnew.FromMM(q['h'])))
        ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu if q['layer'] == 'F' else pcbnew.B_Cu)
        ls.AddLayer(pcbnew.F_Mask if q['layer'] == 'F' else pcbnew.B_Mask)
        pad.SetLayerSet(ls); fp.Add(pad); pad.SetPosition(P(q['x'], q['y']))
        pad.SetOrientation(pcbnew.EDA_ANGLE(q['ang'], pcbnew.DEGREES_T))

    for q in g['texts']:
        t = pcbnew.PCB_TEXT(b); t.SetText(q['s']); t.SetPosition(P(q['x'], q['y']))
        t.SetLayer(pcbnew.B_SilkS if q['back'] else pcbnew.F_SilkS)
        t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(q['size']), pcbnew.FromMM(q['size'])))
        t.SetTextThickness(pcbnew.FromMM(q['size'] * 0.18))
        t.SetTextAngle(pcbnew.EDA_ANGLE(q['ang'], pcbnew.DEGREES_T))
        if q['back']: t.SetMirrored(True)
        b.Add(t)

    for q in g.get('lines', []):
        s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetLayer(pcbnew.B_SilkS if q['back'] else pcbnew.F_SilkS); s.SetWidth(pcbnew.FromMM(q['w']))
        s.SetStart(P(*q['a'])); s.SetEnd(P(*q['b'])); b.Add(s)

    pcb = os.path.join(D, N + '.kicad_pcb')
    pcbnew.SaveBoard(pcb, b)
    pro = os.path.join(D, N + '.kicad_pro')
    if not os.path.exists(pro):
        json.dump({'meta': {'filename': N + '.kicad_pro', 'version': 1}}, open(pro, 'w'))

    # ---- fab outputs: Gerbers + NPTH drill, zip, renders ----
    G = os.path.join(D, 'fab', 'gerbers'); os.makedirs(G, exist_ok=True)
    for f in glob.glob(G + '/*'): os.remove(f)
    run = lambda *a: subprocess.run(['kicad-cli', 'pcb', *a], check=True, capture_output=True)
    run('export', 'gerbers', '--layers', 'F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts',
        '--subtract-soldermask', '-o', G + '/', pcb)
    run('export', 'drill', '--format', 'excellon', '--excellon-separate-th', '--generate-map', '--map-format', 'gerberx2',
        '-o', G + '/', pcb)
    for f in glob.glob(G + '/*-PTH*') + glob.glob(G + '/*Paste*'): os.remove(f)
    with zipfile.ZipFile(os.path.join(D, 'fab', N + '_gerbers.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(glob.glob(G + '/*')): z.write(f, os.path.basename(f))
    for side in ('top', 'bottom'):
        run('render', '--side', side, '--quality', 'basic', '--width', '1600', '--height', '1200', '--zoom', '1.0',
            '-o', os.path.join(D, 'fab', f'{N}_{side}.png'), pcb)
    print('saved', N, g['size'], 'mm,', len(g['edges']), 'edges', len(g['bites']), 'bites', len(g['pads']), 'pads')

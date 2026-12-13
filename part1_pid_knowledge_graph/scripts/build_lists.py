"""Project 5 deliverable: equipment list + instrument list for the Ruttan Mine WTP (as-built M701/M702),
built from the pid-to-kg graph. A&M xlsx standard: xlsxwriter, ASCII only, Formula Guide + Explainer last."""
import json, pathlib, re, sys, collections
import xlsxwriter

ROOT = pathlib.Path(__file__).resolve().parents[1]
G = json.loads((ROOT / "work/kg/graph.json").read_text())
OUT = ROOT / "deliverables/Ruttan_WTP_Equipment_and_Instrument_List.xlsx"
OUT.parent.mkdir(exist_ok=True)

NAVY, AMBER, TEAL, WHITE = "#002B49", "#CF7F00", "#006E7F", "#FFFFFF"
LTGREY, MGREY, LTNAVY, LTAMBER, LTTEAL = "#F4F5F6", "#D0D3D6", "#E8EEF2", "#FFF3CD", "#E6F3F5"
RED_BG, RED_TXT, GRN_BG, GRN_TXT = "#FDECEA", "#C0392B", "#EAF4EE", "#1A6B3C"

def asc(s):
    if s is None: return ""
    s = str(s)
    for a, b in {"—": " - ", "–": "-", "→": "->", "←": "<-", "×": "x", "°": " deg",
                 "…": "...", "“": '"', "”": '"', "‘": "'", "’": "'", "≤": "<=", "≥": ">="}.items():
        s = s.replace(a, b)
    s = s.encode("ascii", "replace").decode()
    return ("'" + s) if s.startswith("=") else s

nodes = {n["id"]: n for n in G["nodes"]}
XNOTES = {}
for xp in (ROOT / "work/extract").glob("page_*.json"):
    xd = json.loads(xp.read_text())
    for sec in ("equipment", "instruments", "components"):
        for it in xd[sec]:
            if it.get("notes"): XNOTES[(xd["page"], it["id"])] = it["notes"]
def xnote(n):
    pv = (n.get("provenance") or [{}])[0]
    return XNOTES.get((pv.get("page"), pv.get("local_id")), "")
edges = G["edges"]
def dwg(n): return ", ".join(sorted(s.replace("SHEET:", "").replace("-", "") for s in n.get("sheets", [])))
def label(nid):
    n = nodes.get(nid)
    if not n: return nid
    if n["type"] == "PipeSegment":
        a = n.get("attributes", {})
        return f"pipe {a.get('line_number') or n.get('line_number') or n.get('label')}"
    return n.get("tag") or n.get("name") or n.get("label")

out_edges = collections.defaultdict(list); in_edges = collections.defaultdict(list)
for e in edges:
    out_edges[e["source"]].append(e); in_edges[e["target"]].append(e)

def seg_context(seg_id):
    """Describe a pipe segment as 'line X, between A and B'."""
    n = nodes[seg_id]; a = n.get("attributes", {})
    ln = a.get("line_number") or n.get("line_number") or ""
    up = [label(e["source"]) for e in in_edges[seg_id] if e["type"] == "FLOWS_TO"]
    dn = [label(e["target"]) for e in out_edges[seg_id] if e["type"] == "FLOWS_TO"]
    return f"{ln} (between {', '.join(up) or '?'} and {', '.join(dn) or '?'})".strip()

# ---------------- equipment rows ----------------
feeds_from = collections.defaultdict(set); feeds_to = collections.defaultdict(set)
for e in edges:
    if e["type"] == "FEEDS":
        feeds_to[e["source"]].add(label(e["target"])); feeds_from[e["target"]].add(label(e["source"]))
parent = {e["source"]: e["target"] for e in edges if e["type"] == "PART_OF" and nodes[e["source"]]["type"] == "Equipment"}
SERVICE = {  # service description, from drawing text and the KGS report (section 3.1.3)
    "reactor": "Lime neutralisation reactor: contaminated pit water + lime slurry, pH raised to precipitate metals",
    "agitated_tank": "Lime slurry storage / mixing",
    "agitator": "Mixing", "positive_displacement_pump": "Lime slurry transfer (progressive cavity)",
    "pump": "Contaminated water supply from Ruttan open pit to WTP", "centrifugal_pump": "Raw water supply to WTP",
    "mixer": "Lime slaking (quicklime + raw water -> lime slurry)", "silo": "Dry lime storage",
    "feeder": "Dry lime discharge from silo", "conveyor": "Dry lime to slaker", "pond": "Water storage / settling",
    "tank": "Annex utility water", "vessel": "Annex water expansion", "package_unit": "Vendor mobile pump station (raw water)",
}
eq_rows = []
for n in nodes.values():
    if n["type"] != "Equipment": continue
    a = n.get("attributes", {})
    attrs = "; ".join(f"{k}: {v}" for k, v in a.items() if k not in ("status", "part_of", "notes") and v)
    svc = SERVICE.get(n.get("kind"), "")
    if n.get("kind") == "positive_displacement_pump":
        tgt = ", ".join(sorted(feeds_to[n["id"]]))
        svc = f"Lime slurry transfer to {tgt}" if tgt else svc
    if n["id"] in ("MILLPOND",) or n.get("label") == "MILL POND":
        svc = "Treated water receiver; gravity discharge to Ruttan Lake"
    if n.get("label") == "RAW WATER POND": svc = "Raw water source for slaking and annex"
    prov = (n.get("provenance") or [{}])[0]
    eq_rows.append([
        n.get("tag") or "(untagged)", n.get("name") or n.get("label"), n.get("kind", "").replace("_", " "),
        svc, label(parent[n["id"]]) if n["id"] in parent else "",
        ", ".join(sorted(feeds_from[n["id"]])), ", ".join(sorted(feeds_to[n["id"]])),
        attrs, dwg(n), n.get("confidence", ""), n.get("notes") or xnote(n),
    ])
eq_rows.sort(key=lambda r: (r[8], r[2], r[0]))

# ---------------- instrument rows ----------------
ins_rows = []
for n in nodes.values():
    if n["type"] != "Instrument": continue
    a = n.get("attributes", {})
    meas = [e for e in out_edges[n["id"]] if e["type"] == "MEASURES"]
    senses, where = "", ""
    for e in meas:
        t = nodes[e["target"]]
        if t["type"] == "PipeSegment": senses, where = "pipe", seg_context(t["id"])
        elif t["type"] == "Instrument": senses, where = "in-line element", f"via {label(t['id'])}: " + next(
            (seg_context(x["target"]) for x in out_edges[t["id"]] if x["type"] == "MEASURES" and nodes[x["target"]]["type"] == "PipeSegment"), "")
        else: senses, where = t["type"].lower(), label(t["id"])
    if not meas and a.get("inline"):
        # in-line element: segment upstream of it
        up = [e["source"] for e in in_edges[n["id"]] if e["type"] == "FLOWS_TO"]
        if up: senses, where = "in-line", seg_context(up[0])
    acts = sorted({label(e["target"]) for e in out_edges[n["id"]] if e["type"] in ("SIGNAL_TO", "ACTUATES")
                   and e.get("purpose", e.get("attributes", {}).get("purpose")) in ("control", None)})
    sig_in = sorted({label(e["source"]) for e in in_edges[n["id"]] if e["type"] == "SIGNAL_TO"})
    loops = sorted({nodes[e["target"]].get("label", e["target"]).replace("LOOP:", "") for e in out_edges[n["id"]] if e["type"] == "MEMBER_OF"})
    role = a.get("role") or n.get("role") or ""
    var = a.get("variable") or n.get("variable") or ""
    func = "Measures" if role in ("element", "transmitter", "indicator", "switch") else ("Controls" if role in ("controller", "hand_switch") else role)
    ins_rows.append([
        n.get("tag") or a.get("function") or n.get("label"), n.get("name") or "", var, role.replace("_", " "),
        a.get("location") or n.get("location") or "", where, ", ".join(acts), ", ".join(sig_in),
        ", ".join(loops), dwg(n), n.get("confidence", ""), xnote(n),
    ])
ins_rows.sort(key=lambda r: (r[9], r[2], r[0]))

loop_rows = []
for n in nodes.values():
    if n["type"] != "ControlLoop": continue
    a = n.get("attributes", {})
    j = lambda k: ", ".join(a.get(k) or n.get(k) or [])
    loop_rows.append([n.get("label", n["id"]).replace("LOOP:", ""), a.get("loop_type") or n.get("loop_type", ""),
                      a.get("variable") or n.get("variable", ""), j("sensors"), j("controllers"), j("final_elements"),
                      a.get("description") or n.get("description", ""), dwg(n)])
loop_rows.sort()

line_rows = {}
for n in nodes.values():
    if n["type"] != "PipeSegment": continue
    a = n.get("attributes", {}); ln = a.get("line_number") or n.get("line_number")
    if not ln or ln in line_rows: continue
    line_rows[ln] = [ln, a.get("size") or "", a.get("service") or "", dwg(n)]
line_rows = sorted(line_rows.values())

qa = (ROOT / "work/kg/qa_report.md").read_text()
qa_rows = [[c.strip() for c in l.strip("|").split("|")] for l in qa.splitlines()
           if re.match(r"^\| (warning|info|error) \| ", l) and l.count("|") > 6]

# ---------------- workbook ----------------
wb = xlsxwriter.Workbook(str(OUT), {"strings_to_numbers": False})
F = lambda **k: wb.add_format({"font_name": "Arial", "font_size": 10, "valign": "top", **k})
title = F(bold=True, font_size=14, font_color=NAVY); sub = F(italic=True, font_color="#3A3A3A")
hdr = F(bold=True, font_size=9, font_color=WHITE, bg_color=NAVY, text_wrap=True, border=1, border_color=MGREY)
cell = F(text_wrap=True, border=1, border_color=MGREY); band = F(text_wrap=True, border=1, border_color=MGREY, bg_color=LTGREY)
banner = lambda col: F(bold=True, font_color=WHITE, bg_color=col)
code = F(font_name="Courier New", font_size=9, bg_color=LTAMBER, text_wrap=True, border=1, border_color=MGREY)
lowconf = F(bg_color=LTAMBER, font_color="#7D4E00")
audit = []

def sheet(name, tab, heading, subtitle, cols, rows, widths):
    ws = wb.add_worksheet(name); ws.set_tab_color(tab); ws.hide_gridlines(2)
    ws.write(0, 0, asc(heading), title); ws.write(1, 0, asc(subtitle), sub)
    for c, (h, w) in enumerate(zip(cols, widths)):
        ws.write(3, c, asc(h), hdr); ws.set_column(c, c, w)
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            v = v if isinstance(v, (int, float)) else asc(v); audit.append(v)
            ws.write(4 + r, c, v, band if r % 2 else cell)
    ws.freeze_panes(4, 1); ws.autofilter(3, 0, 3 + max(len(rows), 1), len(cols) - 1)
    return ws

SRC = "Source: KGS Group report to Manitoba ECC (registry 294.30, 20250618 letter), App. A, pp. 50-51: as-built P&IDs M701/M702 rev 0 (23/10/26)."
# Instructions
ws = wb.add_worksheet("Instructions"); ws.set_tab_color(NAVY); ws.hide_gridlines(2); ws.set_column(0, 0, 4); ws.set_column(1, 1, 110)
lines = [
    ("Ruttan Mine WTP - Equipment and Instrument List (machine-extracted)", title),
    (SRC, sub), ("", None),
    ("WHAT THIS IS", banner(NAVY)),
    ("Equipment list and instrument list for the Ruttan Mine lime water treatment plant and its pumping stations, built with the", cell),
    ("ScottDuncanAI P&ID-to-Knowledge-Graph skill (pid-to-kg 0.1.0) from the two AS-BUILT P&ID sheets. Claude read the drawings;", cell),
    ("scripts built and checked the graph (0 errors; 2 warnings reviewed and accepted, see QA Open Items).", cell),
    ("", None), ("SCOPE", banner(TEAL)),
    ("Included: M701 P&ID Water Treatment Plant (page 50) and M702 P&ID Pumping Stations (page 51), both AS-BUILT rev 0.", cell),
    ("Excluded: M772/M773 (pages 62-63), the 2014 DRAFT C-770 design (not for construction). A second configuration of the same plant;", cell),
    ("merging it would mix two plants. General arrangement M710 and site plans were not extracted.", cell),
    ("", None), ("HOW TO READ IT", banner(TEAL)),
    ("Equipment List: one row per item. 'Fed by' / 'Feeds' come from tracing pipe runs through valves and fittings to the next equipment.", cell),
    ("Instrument List: 'Senses at' is where the instrument contacts the process; 'Acts on' is what a switch or controller drives.", cell),
    ("Control Loops: grouped by ISA letter + number. On this plant almost every loop is manual (hand switches) or monitoring.", cell),
    ("Confidence is Claude's probability the row is right as read (0.95 crisp and confirmed, 0.7 partly legible, 0.5 inferred).", cell),
    ("", None), ("KEY FINDINGS FROM THE DRAWINGS", banner(AMBER)),
    ("1. No closed control loops are drawn on the as-built: pH probes AE-12/AE-22 and flowmeters FIT-1/FIT-2 have no drawn controller.", cell),
    ("   Lime dose is set manually (hand switches on injection pumps). The draft C-770 design added speed control (SC/FS loops).", cell),
    ("2. Tag HS-S2 is printed twice on M701 (Injection Pump 2 and Slaker Transfer Pump) - a drawing error to raise with KGS.", cell),
    ("3. Reactors 1/2, Storage 1/2, the injection pumps and the slaker transfer pump carry no equipment tags on the as-built.", cell),
    ("4. Pump riser line numbers at Pumping Station 1 (6\"/8\"-CTW-007..010) are inconsistent between pumps as printed.", cell),
    ("5. Annex in-line unit (HS-A5) is not labelled; read as booster pump or heater at confidence 0.55.", cell),
    ("", None), ("CAUTION", banner(NAVY)),
    ("Machine-extracted from public drawings. Must be reviewed by a qualified engineer before use for design, operations, MOC, HAZOP or LOPA.", cell),
    ("The drawings are public records; KGS Group retains copyright. Treat as free to read and test against, not to republish.", cell),
]
for r, (t, f) in enumerate(lines):
    if t: ws.write(r, 1, asc(t), f); audit.append(t)

sheet("Equipment List", AMBER, "Equipment List", SRC,
      ["Tag", "Description (as printed)", "Type", "Service", "Mounted on", "Fed by", "Feeds", "Data (as printed)",
       "Drawing", "Confidence", "Notes"], eq_rows, [12, 34, 18, 40, 12, 30, 30, 32, 9, 10, 45])
sheet("Instrument List", AMBER, "Instrument List", SRC,
      ["Tag", "Description", "Variable", "Function", "Mounted", "Senses at (process location)", "Acts on", "Signals from",
       "Loop", "Drawing", "Confidence", "Notes"], ins_rows, [11, 34, 14, 13, 12, 55, 18, 20, 12, 9, 10, 40])
sheet("Control Loops", TEAL, "Control Loops (derived)", "Grouped by ISA variable letter + loop number; cascades and actuation from drawn signal lines.",
      ["Loop", "Type", "Variable", "Sensors", "Controllers", "Final elements", "Description", "Drawing"],
      loop_rows, [10, 11, 13, 24, 18, 22, 70, 9])
sheet("Line List", TEAL, "Line List (as printed)", "Line numbering: size - system - sequence. RW raw water, L lime, CTW contaminated water, LS lime slurry, TW treated water.",
      ["Line number", "Size", "Service", "Drawing"], line_rows, [55, 10, 10, 10])
sheet("QA Open Items", TEAL, "QA Open Items", "From kg/qa_report.md. Errors must be zero; warnings were re-checked on the drawing.",
      ["Severity", "Page", "Code", "Item", "Message", "Re-check tiles"], qa_rows, [10, 6, 24, 16, 90, 14])

# Formula Guide (column derivation rules) - second to last
ws = wb.add_worksheet("Formula Guide"); ws.set_tab_color(AMBER); ws.hide_gridlines(2)
ws.write(0, 0, "Formula Guide - how each column is derived", title)
ws.write(1, 0, "Rules the graph builder applies. GREEN/AMBER/RED read as the confidence bands used in the lists.", sub)
for c, (h, w) in enumerate(zip(["Column", "Derivation rule", "GREEN", "AMBER", "RED", "Evidence on these drawings"], [20, 60, 16, 16, 16, 50])):
    ws.write(3, c, h, hdr); ws.set_column(c, c, w)
guide = [
    ("Confidence", "P(item right as written): 0.95 crisp + confirmed in 2 tiles; 0.85 read once; 0.7 one char/symbol unsure; 0.5 inferred", ">= 0.85", "0.6 - 0.84", "< 0.6", "Annex unit 0.55; open-pit suction lines 0.8 (inferred)"),
    ("Fed by / Feeds", "Walk FLOWS_TO from each equipment through pipe segments, valves, fittings, in-line instruments and off-page links to the next equipment or boundary", "Arrow drawn", "Direction inferred", "Unconnected", "Off-page pairs M701 <-> M702 matched on drawing no. + line number"),
    ("Senses at", "Field sensor 'measures' item; in-line element measures segment just upstream; transmitter inherits from the element that signals it", "On equipment / in-line", "Inherited", "Not located", "FIT-1 inherits FE-1 on 10\"-CTW-003"),
    ("Acts on", "Drawn signal lines with purpose 'control' from switch/controller to pump, agitator or valve", "Drawn", "Via panel/interconnect", "Missing", "SC-1 -> PU-1 via XC-1A interconnect"),
    ("Loop", "Group by first ISA letter + number (H-R11, S-1, F-1); controller output followed through relays to final element", "control", "manual/monitoring", "no sensor", "S-1/S-2/S-14/S-15 speed loops have no drawn sensor"),
    ("Drawing", "Sheet(s) the item was read from; tags on several sheets merge into one row", "1 sheet", "2 sheets", "Tag reused", "HS-S2 printed twice on M701"),
]
for r, row in enumerate(guide):
    for c, v in enumerate(row): ws.write(4 + r, c, asc(v), code if c == 1 else cell); audit.append(v)
ws.conditional_format(4, 2, 9, 2, {"type": "no_blanks", "format": wb.add_format({"bg_color": GRN_BG, "font_color": GRN_TXT})})
ws.conditional_format(4, 3, 9, 3, {"type": "no_blanks", "format": wb.add_format({"bg_color": LTAMBER, "font_color": "#7D4E00"})})
ws.conditional_format(4, 4, 9, 4, {"type": "no_blanks", "format": wb.add_format({"bg_color": RED_BG, "font_color": RED_TXT})})

# Formula Explainer - last: two traced worked examples + blank template
ws = wb.add_worksheet("Formula Explainer"); ws.set_tab_color(TEAL); ws.hide_gridlines(2)
ws.write(0, 0, "Formula Explainer - two items traced end to end", title)
ws.write(1, 0, "Left: a clean, confirmed item. Middle: the weakest item on the sheet. Right: blank template to trace your own.", sub)
for c, (h, w) in enumerate(zip(["Step", "FIT-1 (clean)", "Annex in-line unit (weakest)", "Your item"], [26, 50, 50, 30])):
    ws.write(3, c, h, hdr); ws.set_column(c, c, w)
ex = [
    ("1. Read on drawing", "Bubble FIT over 1, tile r3c2 of M701, crisp text-layer tag", "Unlabelled horizontal vessel with motor, tile r3c4 + zoom crop", ""),
    ("2. Symbol -> type", "Circle = field device; FIT = flow indicating transmitter", "No legend match; kind 'other'", ""),
    ("3. Connection", "Signal from FE-1 (magmeter, in-line on 10\"-CTW-003)", "Line from Annex Tank in, line to S.N.V. out; HS-A5 starts it", ""),
    ("4. Location rule", "Transmitter inherits FE-1 location -> segment upstream of FE-1", "Equipment: located by its own bbox", ""),
    ("5. Confidence", "0.95 (crisp, confirmed)", "0.55 (function inferred)", ""),
    ("6. QA result", "No warning", "low_confidence info item - engineer to confirm", ""),
    ("Disposition", "USE", "VERIFY ON SITE", ""),
]
for r, row in enumerate(ex):
    for c, v in enumerate(row): ws.write(4 + r, c, asc(v), cell); audit.append(v)
ws.write(13, 0, "Reading notes: confidence is not a score to average; any item < 0.6 needs field verification before it enters a maintenance or MOC register.", sub)

bad = [v for v in audit if isinstance(v, str) and (v.startswith("=") or any(ord(ch) > 127 for ch in v))]
assert not bad, bad[:5]
wb.close()
print("wrote", OUT, "| equipment", len(eq_rows), "| instruments", len(ins_rows), "| loops", len(loop_rows), "| lines", len(line_rows))

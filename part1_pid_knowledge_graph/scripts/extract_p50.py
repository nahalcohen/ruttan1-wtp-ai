"""Page 50 extraction: KGS drawing 21-1357-001 M701 rev 0 (AS-BUILT), P&ID Water Treatment Plant.

Read visually from pages/page_50 tiles r1c1..r3c4 plus crop of the annex area.
Tags taken verbatim from the PDF text layer.
"""
import json, pathlib

E, C, I, L, S, O, B, U = [], [], [], [], [], [], [], []

def eq(id, kind, name=None, tag=None, bbox=None, part_of=None, attrs=None, conf=0.9, notes=None):
    d = {"id": id, "kind": kind, "confidence": conf}
    if tag: d["tag"] = tag
    if name: d["name"] = name
    if bbox: d["bbox"] = bbox
    if part_of: d["part_of"] = part_of
    if attrs: d["attributes"] = attrs
    if notes: d["notes"] = notes
    E.append(d)

def comp(id, kind, size=None, bbox=None, conf=0.85, name=None, notes=None, tag=None):
    d = {"id": id, "kind": kind, "confidence": conf}
    if size: d["size"] = size
    if bbox: d["bbox"] = bbox
    if name: d["name"] = name
    if notes: d["notes"] = notes
    if tag: d["tag"] = tag
    C.append(d)

def inst(id, tag, bbox, measures=None, location="field", conf=0.9, name=None, notes=None):
    d = {"id": id, "tag": tag, "location": location, "bbox": bbox, "confidence": conf}
    if measures: d["measures"] = measures
    if name: d["name"] = name
    if notes: d["notes"] = notes
    I.append(d)

def line(id, frm, to, path=(), ln=None, size=None, service=None, fd="shown", conf=0.85, notes=None):
    d = {"id": id, "from": frm, "to": to, "path": list(path), "flow_direction": fd, "confidence": conf}
    if ln: d["line_number"] = ln
    if size: d["size"] = size
    if service: d["service"] = service
    if notes: d["notes"] = notes
    L.append(d)

def sig(a, b, purpose="control", type_="electrical", conf=0.85, notes=None):
    d = {"from": a, "to": b, "type": type_, "purpose": purpose, "confidence": conf}
    if notes: d["notes"] = notes
    S.append(d)

# ---------------- equipment ----------------
eq("RX1", "reactor", "REACTOR 1", bbox=[0.14, 0.54, 0.30, 0.61],
   attrs={"volume": "20,000 USGAL", "operating_level": "EL. 302.55m"},
   notes="Untagged on as-built M701 (shown as TK-3 on draft M772)")
eq("RX2", "reactor", "REACTOR 2", bbox=[0.14, 0.28, 0.30, 0.36],
   attrs={"volume": "20,000 USGAL", "operating_level": "EL. 302.55m"},
   notes="Untagged on as-built M701 (shown as TK-4 on draft M772)")
for r, y in ((1, [0.52, 0.56]), (2, [0.25, 0.29])):
    for k, x in enumerate([0.205, 0.235, 0.265, 0.295], start=1):
        eq(f"R{r}-{k}", "agitator", f"REACTOR {r} AGITATOR {k}", tag=f"R{r}-{k}",
           bbox=[x - 0.01, y[0], x + 0.01, y[1]], part_of=f"RX{r}", conf=0.9)
eq("TK1", "agitated_tank", "STORAGE 1", bbox=[0.45, 0.12, 0.49, 0.21],
   attrs={"volume": "25,000 USGAL", "service": "lime slurry storage"},
   notes="Untagged on as-built M701 (TK-1 on draft M772 / GA M710)")
eq("TK2", "agitated_tank", "STORAGE 2", bbox=[0.51, 0.56, 0.55, 0.65],
   attrs={"volume": "25,000 USGAL", "service": "lime slurry storage"},
   notes="Untagged on as-built M701 (TK-2 on draft M772 / GA M710)")
eq("AG-1", "agitator", "AGITATOR AG-1", tag="AG-1", bbox=[0.47, 0.05, 0.49, 0.11], part_of="TK1", conf=0.95)
eq("AG-2", "agitator", "AGITATOR AG-2", tag="AG-2", bbox=[0.54, 0.50, 0.56, 0.55], part_of="TK2", conf=0.95)
eq("IP1", "positive_displacement_pump", "INJECTION PUMP 1", bbox=[0.34, 0.60, 0.39, 0.64],
   attrs={"type": "progressive cavity pump", "service": "lime slurry to Reactor 1"})
eq("IP2", "positive_displacement_pump", "INJECTION PUMP 2", bbox=[0.34, 0.35, 0.39, 0.39],
   attrs={"type": "progressive cavity pump", "service": "lime slurry to Reactor 2"})
eq("S-1", "mixer", "PORTABLE SLAKER S-1", tag="S-1", bbox=[0.55, 0.36, 0.70, 0.42],
   attrs={"volume": "23,200 USGAL", "type": "trailer-mounted lime slaker with paddle shaft"}, conf=0.9)
eq("SILO", "silo", "SILO (lime)", bbox=[0.55, 0.22, 0.58, 0.30])
eq("VBD", "feeder", "VIBRATORY BIN DISCHARGER", bbox=[0.57, 0.25, 0.59, 0.28], part_of="SILO")
eq("SCREW", "conveyor", "SCREW CONVEYOR (silo to slaker)", bbox=[0.56, 0.28, 0.61, 0.31], conf=0.8,
   notes="Screw conveyor drawn below the silo discharge; name inferred from the symbol")
eq("STP", "positive_displacement_pump", "SLAKER TRANSFER PUMP", bbox=[0.58, 0.49, 0.64, 0.53],
   attrs={"type": "progressive cavity pump"})
eq("PU-9", "positive_displacement_pump", "PU-9 STORAGE TRANSFER PUMP", tag="PU-9",
   bbox=[0.62, 0.60, 0.67, 0.65], attrs={"type": "progressive cavity pump"}, conf=0.95)
eq("ANNEX-TK", "tank", "ANNEX TANK", bbox=[0.81, 0.70, 0.84, 0.76])
eq("ANNEX-UNIT", "other", "Annex in-line unit (horizontal vessel with motor, HS-A5)",
   bbox=[0.75, 0.70, 0.78, 0.73], conf=0.55,
   notes="Horizontal cylinder with motor on top, started by HS-A5; likely booster pump or heater, not labelled")
eq("EXP-TK", "vessel", "EXPANSION TANK", bbox=[0.68, 0.79, 0.70, 0.86])

# ---------------- boundaries / OPCs ----------------
B.append({"id": "B-LIME", "name": "LIME TRUCK", "direction": "source", "bbox": [0.61, 0.03, 0.68, 0.08]})
B.append({"id": "B-SNV", "name": "ANNEX S.N.V.", "direction": "sink", "bbox": [0.64, 0.81, 0.67, 0.84]})
B.append({"id": "B-VENT", "name": "VENT TO OUTDOORS", "direction": "sink", "bbox": [0.62, 0.33, 0.64, 0.36]})
O.append({"id": "OPC-TW2", "direction": "out", "name": "TREATED WATER M702", "other_drawing": "M702",
          "line_number": '14"-TW-002', "bbox": [0.04, 0.03, 0.11, 0.06]})
O.append({"id": "OPC-TW1", "direction": "out", "name": "TREATED WATER M702", "other_drawing": "M702",
          "line_number": '14"-TW-001', "bbox": [0.04, 0.08, 0.11, 0.11]})
O.append({"id": "OPC-CTW3", "direction": "in", "name": "CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS",
          "other_drawing": "M702", "line_number": '14"-CTW-003', "bbox": [0.04, 0.81, 0.11, 0.85]})
O.append({"id": "OPC-CTW4", "direction": "in", "name": "CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS",
          "other_drawing": "M702", "line_number": '14"-CTW-004', "bbox": [0.04, 0.88, 0.11, 0.92]})
O.append({"id": "OPC-RW", "direction": "in", "name": "RAW WATER M702", "other_drawing": "M702",
          "line_number": '4"-RW-006', "bbox": [0.82, 0.28, 0.88, 0.31]})

# ---------------- instruments ----------------
inst("AE-12", "AE-12", [0.18, 0.53, 0.19, 0.57], {"item": "RX1"}, name="pH probe w/ temperature sensor", conf=0.95)
inst("AE-22", "AE-22", [0.18, 0.29, 0.19, 0.33], {"item": "RX2"}, name="pH probe w/ temperature sensor", conf=0.95)
inst("LT-1", "LT-1", [0.45, 0.10, 0.47, 0.13], {"item": "TK1"}, name="guided wave radar level transmitter", conf=0.95)
inst("LT-2", "LT-2", [0.51, 0.53, 0.53, 0.56], {"item": "TK2"}, name="guided wave radar level transmitter", conf=0.95)
inst("FE-1", "FE-1", [0.43, 0.66, 0.46, 0.71], name="magnetic flow meter tube", conf=0.95)
inst("FE-2", "FE-2", [0.46, 0.69, 0.48, 0.73], name="magnetic flow meter tube", conf=0.95)
inst("FIT-1", "FIT-1", [0.44, 0.61, 0.46, 0.65], name="flow indicating transmitter", conf=0.95)
inst("FIT-2", "FIT-2", [0.46, 0.74, 0.48, 0.78], name="flow indicating transmitter", conf=0.95)
for r, ys in ((1, [0.47, 0.51]), (2, [0.20, 0.24])):
    for k, x in enumerate([0.205, 0.235, 0.265, 0.295], start=1):
        inst(f"HS-R{r}{k}", f"HS-R{r}{k}", [x - 0.012, ys[0], x + 0.012, ys[1]], name="hand switch start/stop", conf=0.95)
inst("HS-A1", "HS-A1", [0.47, 0.04, 0.49, 0.07], name="hand switch start/stop", conf=0.95)
inst("HS-A2", "HS-A2", [0.54, 0.47, 0.56, 0.50], name="hand switch start/stop", conf=0.95)
inst("HS-S1", "HS-S1", [0.33, 0.58, 0.35, 0.61], name="hand switch (injection pump 1)", conf=0.95)
inst("HS-S2a", "HS-S2", [0.33, 0.33, 0.35, 0.36], name="hand switch (injection pump 2)", conf=0.95,
     notes="Tag HS-S2 is printed twice on M701: here at Injection Pump 2 and at the Slaker Transfer Pump")
inst("HS-S2b", "HS-S2", [0.56, 0.47, 0.58, 0.50], name="hand switch (slaker transfer pump)", conf=0.95,
     notes="Duplicate printed tag HS-S2 (see Injection Pump 2)")
inst("HS-5", "HS-5", [0.55, 0.42, 0.57, 0.45], name="hand switch (slaker S-1 drive)", conf=0.95)
inst("HS-9", "HS-9", [0.60, 0.61, 0.62, 0.64], name="hand switch (PU-9)", conf=0.95)
inst("HS-V1", "HS-V1", [0.58, 0.26, 0.60, 0.29], name="hand switch (vibratory bin discharger)", conf=0.95)
inst("HS-C1", "HS-C1", [0.61, 0.29, 0.63, 0.32], name="hand switch (screw conveyor)", conf=0.95)
inst("HS-A5", "HS-A5", [0.77, 0.67, 0.79, 0.70], name="hand switch (annex unit)", conf=0.95)

# ---------------- components ----------------
# CTW feeds (FE magmeters in-line)
comp("RD-CTW3", "reducer", '14"x10"', [0.44, 0.78, 0.46, 0.80])
comp("RD-CTW4", "reducer", '14"x10"', [0.48, 0.78, 0.50, 0.80])
# Injection pump 1 discharge to Reactor 1
comp("RD-IP1", "reducer", '4"x5"', [0.37, 0.56, 0.39, 0.58])
comp("STR-IP1", "strainer", '4"', [0.30, 0.55, 0.31, 0.57], conf=0.6,
     notes="Box symbol with dot on 4\"-LS-011 near Reactor 1; read as in-line strainer/flush fitting")
comp("CV-IP1", "check_valve", '4"', [0.32, 0.55, 0.33, 0.57], conf=0.75)
comp("V-IP1S", "check_valve", '4"', [0.40, 0.62, 0.41, 0.64], conf=0.75, notes="4\" valve on suction of Injection Pump 1")
# Injection pump 2 discharge to Reactor 2 (three 4"x3" sample/flush ports)
comp("RD-IP2", "reducer", '4"x5"', [0.37, 0.31, 0.39, 0.33])
for k, x in enumerate([0.30, 0.34, 0.38], start=1):
    comp(f"SP-IP2-{k}", "sample_point", '4"x3"', [x - 0.01, 0.26, x + 0.01, 0.28], conf=0.7,
         notes="4\"x3\" angled port on 4\"-LS-012 (flush/sample connection)")
comp("V-IP2S", "check_valve", '4"', [0.40, 0.37, 0.41, 0.39], conf=0.75, notes="4\" valve on suction of Injection Pump 2")
# Storage tank outlets
comp("V-TK1B", "ball_valve", '4"', [0.46, 0.22, 0.47, 0.24], conf=0.75)
comp("V-TK2B", "ball_valve", '4"', [0.52, 0.66, 0.53, 0.68], conf=0.75)
comp("V-TK1R", "ball_valve", '4"', [0.50, 0.16, 0.51, 0.18], conf=0.75)
comp("BL-TK1", "blind", '4"', [0.50, 0.19, 0.52, 0.21], conf=0.8, name="4\" valve + NO BLIND (spare nozzle)")
comp("BL-TK2", "blind", '4"', [0.55, 0.62, 0.57, 0.64], conf=0.8, name="4\" valve + NO BLIND (spare nozzle)")
comp("DR-TK1L", "drain", '2"', [0.44, 0.14, 0.45, 0.17], conf=0.8)
comp("DR-TK2L", "drain", '2"', [0.50, 0.58, 0.51, 0.61], conf=0.8)
comp("DR-TK1R", "drain", '2"', [0.51, 0.15, 0.52, 0.18], conf=0.8)
# Slaker transfer pump: suction / discharge / storage fill valves
comp("V-S1OUT", "ball_valve", '4"', [0.71, 0.39, 0.72, 0.41], conf=0.75)
comp("RD-S1OUT", "reducer", '8"x4"', [0.67, 0.39, 0.69, 0.41])
comp("RD-STPS", "reducer", '5"x4"', [0.63, 0.50, 0.64, 0.52])
comp("RD-STPD", "reducer", '4"x6"', [0.57, 0.46, 0.58, 0.48])
comp("DR-STP", "drain", '1/2"', [0.60, 0.47, 0.61, 0.49], conf=0.8)
comp("V-LS005", "ball_valve", '4"', [0.56, 0.45, 0.57, 0.47], conf=0.75)
comp("CV-LS005", "check_valve", '4"', [0.56, 0.43, 0.57, 0.45], conf=0.75)
comp("V-LS006", "ball_valve", '4"', [0.56, 0.48, 0.57, 0.50], conf=0.75)
comp("CV-LS006", "check_valve", '4"', [0.56, 0.50, 0.57, 0.52], conf=0.75)
# Raw water to slaker bottom
comp("V-RWS1", "ball_valve", '4"', [0.63, 0.43, 0.64, 0.45], conf=0.75)
# Flush connection RW-007 -> LS-013
comp("RD-RW7", "reducer", '2"x4"', [0.78, 0.43, 0.79, 0.45])
comp("BV-RW7A", "ball_valve", '2"', [0.75, 0.43, 0.76, 0.45], conf=0.75)
comp("HOSE-RW7", "flexible_hose", '2"', [0.73, 0.43, 0.75, 0.45], conf=0.8)
comp("BV-RW7B", "ball_valve", '2"', [0.72, 0.43, 0.73, 0.45], conf=0.75)
# PU-9
comp("RD-PU9S", "reducer", '6"x4"', [0.68, 0.61, 0.69, 0.63])
comp("RD-PU9D", "reducer", '5"x4"', [0.64, 0.58, 0.65, 0.60])
comp("V-PU9D", "check_valve", '4"', [0.64, 0.56, 0.65, 0.58], conf=0.7)
comp("CAP-LS008", "blind", '4"', [0.58, 0.55, 0.59, 0.57], conf=0.7, name="4\" capped branch on 4\"-LS-008")
# Lime fill
comp("HOSE-L1", "flexible_hose", '4"', [0.64, 0.08, 0.65, 0.11], conf=0.85, name="truck fill hose")
comp("DR-L1", "drain", '1/2"', [0.65, 0.22, 0.66, 0.23], conf=0.8)
comp("RD-SCREW", "reducer", '5"x4"', [0.60, 0.32, 0.61, 0.34])
# Raw water header
comp("BV-RW6", "ball_valve", '2"', [0.81, 0.37, 0.82, 0.39], conf=0.75, name="2\" ball valve with cap (hose connection)")
comp("V-RW6", "check_valve", '4"', [0.80, 0.40, 0.81, 0.42], conf=0.7)
comp("STR-RW6", "strainer", '4"', [0.80, 0.42, 0.81, 0.44], conf=0.85)
comp("DR-RW6", "drain", '1/2"', [0.80, 0.45, 0.81, 0.47], conf=0.8)
comp("BL-RW", "blind", '4"', [0.74, 0.50, 0.76, 0.52], conf=0.7, name="4\" valve + NO BLIND (spare branch)")
comp("RD-RWEND", "reducer", '4"x2"', [0.80, 0.58, 0.81, 0.60])
comp("DR-RWEND", "drain", '2"', [0.80, 0.60, 0.81, 0.64], conf=0.75, notes="2\" ball valve with cap at end of header")
comp("BV-RW8", "ball_valve", '2"', [0.82, 0.62, 0.83, 0.64], conf=0.75)
comp("HOSE-RW8", "flexible_hose", '2"', [0.82, 0.64, 0.83, 0.69], conf=0.8)
# Annex water
comp("RD-AN1", "reducer", '2"x1 1/4"', [0.79, 0.71, 0.80, 0.73])
comp("RV-AN", "relief_valve", '1/2"', [0.73, 0.70, 0.74, 0.72], conf=0.6, notes="1/2\" angle valve on annex line; read as relief")
comp("RD-AN2", "reducer", '1 1/4"x3/4"', [0.71, 0.71, 0.72, 0.73])
comp("PRV-AN", "pressure_regulator", '1/2"', [0.68, 0.71, 0.69, 0.74], conf=0.6)
comp("V-AN", "gate_valve", '3/4"', [0.66, 0.71, 0.67, 0.73], conf=0.8)
comp("DR-EXP", "drain", '1/2"', [0.69, 0.73, 0.70, 0.75], conf=0.8)
comp("V-EXP", "gate_valve", '1/2"', [0.69, 0.75, 0.70, 0.77], conf=0.8)
comp("HOSE-EXP", "flexible_hose", '1/2"', [0.69, 0.77, 0.70, 0.80], conf=0.8)

# ---------------- lines ----------------
line("L1", "OPC-CTW3", "RX1", ["RD-CTW3", "FE-1"], '14"-CTW-003 / 10"-CTW-003', '14"/10"', "CTW")
line("L2", "OPC-CTW4", "RX2", ["RD-CTW4", "FE-2"], '14"-CTW-004 / 10"-CTW-004', '14"/10"', "CTW")
line("L3", "RX1", "OPC-TW1", [], '14"-TW-001', '14"', "TW")
line("L4", "RX2", "OPC-TW2", [], '14"-TW-002', '14"', "TW")
line("L5", "TK1", "IP1", ["V-TK1B", "V-IP1S"], '4"-LS-009', '4"', "LS")
line("L6", "IP1", "RX1", ["RD-IP1", "CV-IP1", "STR-IP1"], '4"-LS-011', '4"', "LS")
line("L7", "TK2", "IP2", ["V-TK2B", "V-IP2S"], '4"-LS-010', '4"', "LS")
line("L8", "IP2", "RX2", ["RD-IP2", "SP-IP2-3", "SP-IP2-2", "SP-IP2-1"], '4"-LS-012', '4"', "LS")
line("L9", "TK1", "RX1", [], '4"-LS-017', '4"', "LS", conf=0.75,
     notes="From Storage 1 upper side nozzle to Reactor 1 top; read as overflow/gravity line")
line("L10", "TK2", "RX2", [], '4"-LS-018', '4"', "LS", conf=0.75,
     notes="From Storage 2 upper side nozzle to Reactor 2 top; read as overflow/gravity line")
line("L11", "TK1", "PU-9", ["V-TK1R", "RD-PU9S"], '4"-LS-007', '4"', "LS", conf=0.8)
line("L12", "PU-9", "TK2", ["RD-PU9D", "V-PU9D"], '4"-LS-008', '4"', "LS", conf=0.85)
line("L13", "S-1", "STP", ["RD-S1OUT", "V-S1OUT", "RD-STPS"], '4"-LS-013', '4"', "LS")
line("L14", "STP", "TK1", ["DR-STP", "RD-STPD", "V-LS005", "CV-LS005"], '4"-LS-005', '4"', "LS", conf=0.8)
line("L15", {"line": "L14", "after": "RD-STPD"}, "TK2", ["V-LS006", "CV-LS006"], '4"-LS-006', '4"', "LS", conf=0.8)
line("L16", "B-LIME", "S-1", ["HOSE-L1", "DR-L1"], '4"-L-001', '4"', "L")
line("L17", "SILO", "SCREW", [], None, None, "L", conf=0.8, notes="Silo cone via vibratory bin discharger to screw conveyor")
line("L18", "SCREW", "S-1", ["RD-SCREW"], None, '4"', "L", conf=0.85)
line("L19", "S-1", "B-VENT", [], None, None, "vent", conf=0.85)
line("L20", "OPC-RW", {"line": "L20", "after": "DR-RW6"} if False else "RW-HDR", [], '4"-RW-006', '4"', "RW")
# header modelled as a pseudo-run: OPC -> strainer etc -> end drain; branches tee off it
L.pop()
line("L20", "OPC-RW", "DR-RWEND", ["BV-RW6", "V-RW6", "STR-RW6", "DR-RW6", "BL-RW", "RD-RWEND"], '4"-RW-006', '4"', "RW",
     notes="Raw water header; ends at a 2\" capped ball valve")
line("L21", {"line": "L20", "after": "DR-RW6"}, {"line": "L13", "after": "V-S1OUT"},
     ["RD-RW7", "BV-RW7A", "HOSE-RW7", "BV-RW7B"], '4"-RW-007', '4"/2"', "RW", conf=0.8,
     notes="Flush water hose connection into the slaker discharge line")
line("L22", {"line": "L20", "after": "BL-RW"}, "S-1", ["V-RWS1"], '4"-RW-XXX', '4"', "RW", conf=0.85,
     notes="Raw (dilution) water to slaker; line number printed as RW-XXX")
line("L23", {"line": "L20", "after": "BL-RW"}, "ANNEX-TK", ["BV-RW8", "HOSE-RW8"], '1 1/2"-RW-008', '1 1/2"', "RW")
line("L24", "ANNEX-TK", "ANNEX-UNIT", ["RD-AN1"], None, '2"', "RW", fd="inferred", conf=0.7)
line("L25", "ANNEX-UNIT", "B-SNV", ["RV-AN", "RD-AN2", "PRV-AN", "V-AN"], None, '3/4"', "RW", conf=0.7)
line("L26", {"line": "L25", "after": "RD-AN2"}, "EXP-TK", ["DR-EXP", "V-EXP", "HOSE-EXP"], None, '1/2"', "RW",
     fd="inferred", conf=0.75)
# drains on tank nozzle lines
line("L27", {"line": "L9"}, "DR-TK1L", [], None, '2"', "LS", conf=0.7)
line("L28", {"line": "L10"}, "DR-TK2L", [], None, '2"', "LS", conf=0.7)
line("L29", {"line": "L11", "after": "V-TK1R"}, "DR-TK1R", [], None, '2"', "LS", conf=0.7)
line("L30", "TK1", "BL-TK1", [], None, '4"', "LS", conf=0.7)
line("L31", "TK2", "BL-TK2", [], None, '4"', "LS", conf=0.7)
line("L32", {"line": "L12", "after": "V-PU9D"}, "CAP-LS008", [], None, '4"', "LS", conf=0.7)

# PI gauges (field) on annex line
inst("PI-A1", "PI-A1", [0.70, 0.70, 0.72, 0.73], {"line": "L25", "after": "RD-AN2"}, name="pressure indicator", conf=0.9)
inst("PI-A2", "PI-A2", [0.68, 0.69, 0.70, 0.72], {"line": "L25", "after": "PRV-AN"}, name="pressure indicator", conf=0.85,
     notes="Drawn on the pressure regulator branch")

# ---------------- signals ----------------
sig("FE-1", "FIT-1", "measurement")
sig("FE-2", "FIT-2", "measurement")
for r in (1, 2):
    for k in range(1, 5):
        sig(f"HS-R{r}{k}", f"R{r}-{k}")
sig("HS-A1", "AG-1"); sig("HS-A2", "AG-2")
sig("HS-S1", "IP1"); sig("HS-S2a", "IP2"); sig("HS-S2b", "STP")
sig("HS-5", "S-1"); sig("HS-9", "PU-9"); sig("HS-V1", "VBD"); sig("HS-C1", "SCREW"); sig("HS-A5", "ANNEX-UNIT")
sig("AE-12", "RX1", "measurement", conf=0.6, notes="Electrical lead from AE-12 bubble to probe in Reactor 1; no transmitter or controller drawn")
S.pop()  # AE is already located on RX1 via measures; avoid a signal into equipment

page = {
    "schema_version": "1.0",
    "page": 50,
    "sheet": {"drawing_number": "M701", "title": "P&ID WATER TREATMENT PLANT", "revision": "0",
              "drawing_type": "pid", "issue_status": "as-built (issued as-built 23/10/26; field observations 2023/07/11)",
              "legend_notes": [
                  "Drawing 21-1357-001 M701, Contract C-700, Ruttan Mine Site Remediation; original project 10-1357-02",
                  "Line numbering size-system-sequence: RW raw water, L lime, CTW contaminated water, LS lime slurry, TW treated water",
                  "AS-BUILT revisions based on field observations by KGS Group 2023/07/11; design of these changes not verified by KGS",
                  "Legend shows AIT (pH transmitter), SC/SK speed control, FS flow switch, XC control panel; none of these are drawn on M701",
                  "Material breaks HDPE / carbon steel / stainless steel and building interior/exterior marks shown; not modelled as items"]},
    "equipment": E, "components": C, "instruments": I, "lines": L, "signals": S,
    "off_page_connectors": O, "boundaries": B,
    "tiles_reviewed": [f"r{r}c{c}" for r in (1, 2, 3) for c in (1, 2, 3, 4)],
    "unreadable": [],
}
out = pathlib.Path(__file__).resolve().parents[1] / "work/extract/page_50.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(page, indent=1))
print("wrote", out, len(E), "equipment", len(I), "instruments", len(L), "lines")

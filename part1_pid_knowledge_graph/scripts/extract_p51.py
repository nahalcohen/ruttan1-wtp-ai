"""Page 51 extraction: KGS drawing 21-1357-001 M702 rev 0 (AS-BUILT), P&ID Pumping Stations.

Details 1 (Pumping Station 1, open pit), 2 (Pumping Station 2, raw water pond),
3 (Mill Pond discharge), 4 (surge anticipating relief valve, typical of 2).
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kgx import E, C, I, L, S, O, B, eq, comp, inst, line, sig

# ---------------- equipment ----------------
pumps = {"PU-1": 0.533, "PU-2": 0.590, "PU-14": 0.643, "PU-15": 0.707}
for tag, x in pumps.items():
    eq(tag, "pump", "SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)", tag=tag,
       bbox=[x - 0.012, 0.62, x + 0.012, 0.72], conf=0.95,
       attrs={"type": "submersible, VFD (speed control)", "pit_level_range": "EL 245.0 - 280.0 MASL"})
eq("PU-3", "centrifugal_pump", "PUMP PU-3 (Pumping Station 2, in sea can)", tag="PU-3",
   bbox=[0.65, 0.16, 0.68, 0.21], attrs={"capacity": "100 GPM", "head": "20 PSI"}, conf=0.95)
eq("PU-4", "centrifugal_pump", "PUMP PU-4 (Pumping Station 2)", tag="PU-4",
   bbox=[0.69, 0.16, 0.72, 0.21], attrs={"capacity": "100 GPM", "head": "20 PSI"}, conf=0.95)
eq("RWP", "pond", "RAW WATER POND", bbox=[0.62, 0.03, 0.77, 0.08])
eq("MILLPOND", "pond", "MILL POND", bbox=[0.43, 0.10, 0.53, 0.16], attrs={"level": "EL 285.76m"})
eq("MPS", "package_unit", "VENDOR SKID - MOBILE PUMP STATION", bbox=[0.74, 0.21, 0.78, 0.24], conf=0.85)

# ---------------- boundaries / OPCs ----------------
B.append({"id": "B-PIT", "name": "RUTTAN OPEN PIT", "direction": "source", "bbox": [0.45, 0.55, 0.78, 0.75]})
B.append({"id": "B-PIT-RET", "name": "TO RUTTAN OPEN PIT (surge relief discharge)", "direction": "sink",
          "bbox": [0.27, 0.95, 0.33, 0.97]})
B.append({"id": "B-RLAKE", "name": "RUTTAN LAKE", "direction": "sink", "bbox": [0.15, 0.16, 0.28, 0.22]})
B.append({"id": "B-BLAKE", "name": "BREHAUT LAKE (FUTURE)", "direction": "sink", "status": "future",
          "bbox": [0.18, 0.30, 0.26, 0.37]})
O.append({"id": "OPC-TW2", "direction": "in", "name": "TREATED WATER M701", "other_drawing": "M701",
          "line_number": '14"-TW-002', "bbox": [0.06, 0.37, 0.12, 0.39]})
O.append({"id": "OPC-TW1", "direction": "in", "name": "TREATED WATER M701", "other_drawing": "M701",
          "line_number": '14"-TW-001', "bbox": [0.06, 0.41, 0.12, 0.43]})
O.append({"id": "OPC-CTW4", "direction": "out", "name": "CONTAMINATED WATER M701", "other_drawing": "M701",
          "line_number": '14"-CTW-004', "bbox": [0.06, 0.45, 0.12, 0.47]})
O.append({"id": "OPC-CTW3", "direction": "out", "name": "CONTAMINATED WATER M701", "other_drawing": "M701",
          "line_number": '14"-CTW-003', "bbox": [0.06, 0.49, 0.12, 0.51]})
O.append({"id": "OPC-RW", "direction": "out", "name": "RAW WATER M701", "other_drawing": "M701",
          "line_number": '4"-RW-006', "bbox": [0.71, 0.28, 0.76, 0.31]})

# ---------------- components ----------------
# pump discharge reducers and header tie-ins
for tag, x in pumps.items():
    comp(f"RD-{tag}", "reducer", '8"x6"', [x - 0.008, 0.59, x + 0.008, 0.61])
comp("RD-PU1-H", "reducer", '14"x10" / 10"x8"', [0.53, 0.42, 0.54, 0.46])
comp("RD-PU14-H", "reducer", '14"x10" / 10"x8"', [0.64, 0.42, 0.65, 0.46])
comp("RD-PU2-H", "reducer", '14"x10" / 10"x8"', [0.57, 0.34, 0.59, 0.38])
comp("RD-PU15-H", "reducer", '14"x8"', [0.68, 0.33, 0.69, 0.34])
comp("CAP-UH1", "blind", '8"', [0.52, 0.34, 0.54, 0.38], name="spare 8\" tap (14\"x10\", 10\"x8\", capped)")
comp("CAP-UH2", "blind", '8"', [0.63, 0.34, 0.66, 0.38], name="spare 8\" tap (14\"x10\", 10\"x8\", capped)")
comp("CAP-LH1", "blind", '8"', [0.57, 0.42, 0.59, 0.46], name="spare 8\" tap (14\"x10\", 10\"x8\", capped)")
comp("CAP-LH2", "blind", '8"', [0.66, 0.41, 0.68, 0.43], name="header end 14\"x8\" capped")
# surge anticipating relief valves (detail 4, Singer 106-RPS)
comp("GV-SR3", "gate_valve", '2"', [0.39, 0.48, 0.40, 0.50], conf=0.85)
comp("SRV-3", "relief_valve", '2 1/2"', [0.40, 0.48, 0.42, 0.50], conf=0.85,
     name="SURGE ANTICIPATING RELIEF VALVE (SINGER 106-RPS-L&H 2 1/2\") with low/high surge pressure pilots")
comp("GV-SR4", "gate_valve", '2"', [0.40, 0.44, 0.41, 0.46], conf=0.85)
comp("SRV-4", "relief_valve", '2 1/2"', [0.42, 0.44, 0.44, 0.46], conf=0.85,
     name="SURGE ANTICIPATING RELIEF VALVE (SINGER 106-RPS-L&H 2 1/2\") with low/high surge pressure pilots")
# pumping station 2
comp("FV-3", "check_valve", '4"', [0.65, 0.05, 0.66, 0.07], name="4\" FOOT VALVE", conf=0.9)
comp("FV-4", "check_valve", '4"', [0.69, 0.05, 0.70, 0.07], name="4\" FOOT VALVE", conf=0.9)
comp("CV-PU3", "check_valve", '4"', [0.66, 0.21, 0.67, 0.23], conf=0.9)
comp("CV-PU4", "check_valve", '4"', [0.69, 0.21, 0.70, 0.23], conf=0.9)
comp("GV-RW5", "gate_valve", '4"', [0.69, 0.23, 0.70, 0.25], conf=0.9)

# ---------------- lines ----------------
line("L1", "B-PIT", "PU-1", [], None, None, "CTW", fd="inferred", conf=0.8, notes="Submersible pump suction in pit")
line("L2", "B-PIT", "PU-2", [], None, None, "CTW", fd="inferred", conf=0.8)
line("L3", "B-PIT", "PU-14", [], None, None, "CTW", fd="inferred", conf=0.8)
line("L4", "B-PIT", "PU-15", [], None, None, "CTW", fd="inferred", conf=0.8)
# headers: upper -> 14"-CTW-003, lower -> 14"-CTW-004
line("L5", "PU-15", "OPC-CTW3", ["RD-PU-15", "RD-PU15-H", "GV-SR3"], '6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003',
     '14"', "CTW", conf=0.85, notes="Upper 14\" header; 8\" tap labels on the drawing are inconsistent with the pump riser labels")
line("L6", "PU-2", {"line": "L5", "after": "RD-PU15-H"}, ["RD-PU-2", "RD-PU2-H"], '6"-CTW-008 / 8"-CTW-009', '8"', "CTW", conf=0.85)
line("L7", "PU-14", "OPC-CTW4", ["RD-PU-14", "RD-PU14-H", "GV-SR4"], '6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004',
     '14"', "CTW", conf=0.85)
line("L8", "PU-1", {"line": "L7", "after": "RD-PU14-H"}, ["RD-PU-1", "RD-PU1-H"], '6"-CTW-007 / 8"-CTW-010', '8"', "CTW", conf=0.85)
line("L9", {"line": "L5", "after": "RD-PU15-H"}, "CAP-UH1", [], None, '8"', "CTW", conf=0.8)
line("L10", {"line": "L5", "after": "RD-PU15-H"}, "CAP-UH2", [], None, '8"', "CTW", conf=0.8)
line("L11", {"line": "L7", "after": "RD-PU14-H"}, "CAP-LH1", [], None, '8"', "CTW", conf=0.8)
line("L12", {"line": "L7"}, "CAP-LH2", [], None, '8"', "CTW", conf=0.8)
line("L13", {"line": "L5", "after": "RD-PU15-H"}, "B-PIT-RET", ["SRV-3"], '2"-CTW-005', '2"', "CTW", conf=0.8,
     notes="Surge anticipating relief from the 14\"-CTW-003 main back to the pit (detail 4)")
line("L14", {"line": "L7", "after": "RD-PU14-H"}, "B-PIT-RET", ["SRV-4"], '2"-CTW-006', '2"', "CTW", conf=0.8)
# GV-SR3/4 modelled on the mains as the isolation of the relief tie-in; keep them on the relief branches instead
L[4]["path"] = ["RD-PU-15", "RD-PU15-H"]; L[6]["path"] = ["RD-PU-14", "RD-PU14-H"]
L[12]["path"] = ["GV-SR3", "SRV-3"]; L[13]["path"] = ["GV-SR4", "SRV-4"]
# pumping station 2
line("L15", "RWP", "PU-3", ["FV-3"], '4"-RW-001', '4"', "RW")
line("L16", "RWP", "PU-4", ["FV-4"], '4"-RW-002', '4"', "RW")
line("L17", "PU-3", "OPC-RW", ["CV-PU3"], '4"-RW-004 / 4"-RW-006', '4"', "RW")
line("L18", "PU-4", {"line": "L17", "after": "CV-PU3"}, ["CV-PU4", "GV-RW5"], '4"-RW-005', '4"', "RW")
line("L19", "MPS", {"line": "L18", "after": "CV-PU4"}, [], '4"-RW-003', '4"', "RW", fd="inferred", conf=0.75,
     notes="Tie-in for vendor mobile pump station skid")
# mill pond
line("L20", "OPC-TW2", "MILLPOND", [], '14"-TW-002', '14"', "TW")
line("L21", "OPC-TW1", "MILLPOND", [], '14"-TW-001', '14"', "TW")
line("L22", "MILLPOND", "B-RLAKE", [], '14"-TW-003', '14"', "TW", notes="Gravity discharge")
line("L23", "MILLPOND", "B-RLAKE", [], '14"-TW-004', '14"', "TW", notes="Gravity discharge")
line("L24", {"line": "L22"}, "B-BLAKE", [], None, '14"', "TW", conf=0.7, notes="Dashed grey: future discharge to Brehaut Lake")
line("L25", {"line": "L23"}, "B-BLAKE", [], None, '14"', "TW", conf=0.7, notes="Dashed grey: future discharge to Brehaut Lake")
L[-1]["status"] = L[-2]["status"] = "future"

# ---------------- instruments & signals (Pumping Station 1, per pump) ----------------
grp = {  # pump: (x of field group, y, x of panel group, y)
    "1": (0.39, 0.57, 0.29, 0.60), "2": (0.50, 0.71, 0.41, 0.73),
    "14": (0.53, 0.80, 0.42, 0.82), "15": (0.69, 0.79, 0.80, 0.80)}
for n, (fx, fy, px, py) in grp.items():
    pu = f"PU-{n}"
    b = lambda x, y: [round(x - 0.012, 3), round(y - 0.02, 3), round(x + 0.012, 3), round(y + 0.02, 3)]
    inst(f"SC-{n}", f"SC-{n}", b(fx + 0.025, fy + 0.02), name=f"speed control (VFD) {pu}")
    inst(f"HS-{n}A", f"HS-{n}A", b(fx, fy - 0.01), name="hand switch start/stop (local)")
    inst(f"YSX-{n}A", f"YSX-{n}A", b(fx + 0.025, fy - 0.01), {"item": pu}, name="event switch - FAULT (from VFD)")
    inst(f"YSX-{n}B", f"YSX-{n}B", b(fx + 0.025, fy - 0.03), {"item": pu}, name="event switch - RUN STATUS (from VFD)")
    inst(f"XC-{n}A", f"XC-{n}A", b(fx - 0.04, fy + 0.02), location="local_panel", name="control panel")
    inst(f"XC-{n}B", f"XC-{n}B", b(px + 0.03, py), location="main_panel", name="control panel")
    inst(f"HS-{n}B", f"HS-{n}B", b(px, py), location="main_panel", name="hand switch start/stop (remote)")
    inst(f"SK-{n}", f"SK-{n}", b(px, py + 0.02), location="main_panel", name="speed control station")
    inst(f"YI-{n}B", f"YI-{n}B", b(px, py + 0.04), location="main_panel", name="event indicator - RUN STATUS")
    inst(f"YAX-{n}A", f"YAX-{n}A", b(px, py + 0.06), location="main_panel", name="event alarm - FAULT")
    sig(f"HS-{n}B", f"XC-{n}B"); sig(f"SK-{n}", f"XC-{n}B")
    sig(f"XC-{n}B", f"XC-{n}A", type_="software", notes="communication line between panels")
    sig(f"XC-{n}A", f"SC-{n}", notes="via interconnect")
    sig(f"HS-{n}A", f"SC-{n}")
    sig(f"SC-{n}", pu, "control", notes="VFD speed / start-stop")
    sig(f"SC-{n}", f"YSX-{n}A", "alarm", conf=0.75)
    sig(f"SC-{n}", f"YSX-{n}B", "status", conf=0.75)
    sig(f"YSX-{n}A", f"XC-{n}A", "alarm", conf=0.7)
    sig(f"YSX-{n}B", f"XC-{n}A", "status", conf=0.7)
    sig(f"XC-{n}B", f"YI-{n}B", "status", conf=0.75)
    sig(f"XC-{n}B", f"YAX-{n}A", "alarm", conf=0.75)
inst("HS-P3", "HS-P3", [0.62, 0.18, 0.64, 0.21], name="hand switch (PU-3)", conf=0.95)
inst("HS-P4", "HS-P4", [0.72, 0.17, 0.74, 0.20], name="hand switch (PU-4)", conf=0.95)
sig("HS-P3", "PU-3"); sig("HS-P4", "PU-4")
# pressure gauges in the surge relief detail (untagged)
inst("PI-SR", None, [0.30, 0.83, 0.31, 0.85], {"line": "L13", "after": "GV-SR3"}, name="pressure gauge (surge relief detail, typ.)",
     conf=0.7, notes="Untagged gauge in detail 4, typical of both relief valves")
I[-1]["function"] = "PI"; del I[-1]["tag"]

page = {
    "schema_version": "1.0", "page": 51,
    "sheet": {"drawing_number": "M702", "title": "P&ID PUMPING STATIONS", "revision": "0", "drawing_type": "pid",
              "issue_status": "as-built (issued as-built 23/10/26; field observations 2023/07/11)",
              "legend_notes": [
                  "Drawing 21-1357-001 M702, Contract C-700; details 1 Pumping Station 1, 2 Pumping Station 2, 3 Mill Pond discharge, 4 surge anticipating relief valve",
                  "Ruttan open pit operating range EL 245.0 - 280.0 MASL; Ruttan Lake EL 284.49 max / 245.0 min",
                  "Brehaut Lake discharge drawn dashed grey and marked (FUTURE)",
                  "Pump riser and tap line numbers (6\"/8\"-CTW-007..010) are not consistent between pumps as printed"]},
    "equipment": E, "components": C, "instruments": I, "lines": L, "signals": S,
    "off_page_connectors": O, "boundaries": B,
    "tiles_reviewed": [f"r{r}c{c}" for r in (1, 2, 3) for c in (1, 2, 3, 4)],
    "unreadable": [],
}
out = pathlib.Path(__file__).resolve().parents[1] / "work/extract/page_51.json"
out.write_text(json.dumps(page, indent=1))
print("wrote", out, len(E), "equipment", len(I), "instruments", len(L), "lines")

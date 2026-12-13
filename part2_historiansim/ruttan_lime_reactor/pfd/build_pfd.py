"""Conceptual PFD of RX-1, Ruttan Mine WTP Reactor 1 train.

Run from this folder: python build_pfd.py  -> PFD.svg, PFD.png
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..",
                                ".claude", "skills", "simulate", "pfd-generator", "scripts"))
from pid_lib import PID, EQ, SUB, render  # noqa: E402

LIME = "#8a6d1f"
d = PID(1400, 940)
d.title("RX-1  RUTTAN MINE WTP, REACTOR 1 TRAIN",
        "Acid mine drainage neutralisation with lime slurry | pH cascaded onto slurry flow")

# ---------------------------------------------------------------- equipment bodies
# open pit
d.add('<path d="M 50,540 L 270,540 L 240,800 L 80,800 Z" fill="#f7f8fa" stroke="#343a46" stroke-width="2"/>')
d.add('<path d="M 55,585 L 265,585 L 240,800 L 80,800 Z" fill="#dce8f5"/>')
d.add('<line x1="58" y1="585" x2="262" y2="585" stroke="#1d4e89" stroke-width="1.2" stroke-dasharray="7,5"/>')
d.txt(160, 822, "RUTTAN OPEN PIT", size=12, weight="bold", anchor="middle")
d.txt(160, 838, "water at about EL 265 m", size=9.5, fill=SUB, anchor="middle")

# reactor RX-1
d.vessel(600, 420, 840, 720, level=470)
d.txt(612, 462, "WEIR CREST", size=8.5, fill=SUB, ls=0.3)
# storage 1
d.vessel(1060, 160, 1220, 400, level=230)
# slaker
d.add('<rect x="1230" y="130" width="80" height="60" fill="#f7f8fa" stroke="#343a46" stroke-width="2"/>')
d.txt(1270, 165, "S-1", size=12, weight="bold", anchor="middle")
d.txt(1316, 182, "SLAKER", size=9, fill=SUB)

# ---------------------------------------------------------------- process lines
# AMD feed: pump -> riser -> header -> reactor
d.pipe("M 160,738 L 160,500 L 570,500 L 570,600 L 600,600", arrow=True)
d.txt(172, 522, "2 x 8\" risers / 10\"-CTW-003", size=10.5, fill=SUB)
# overflow
d.pipe("M 840,478 L 920,478 L 920,820 L 1060,820", arrow=True)
d.txt(1068, 816, "14\"-TW-001", size=11, weight="bold")
d.txt(1068, 832, "to settling ponds", size=10, fill=SUB)
# lime slurry: storage -> injection pump -> reactor (dip pipe)
d.pipe("M 1060,340 L 992,340", color=LIME)
d.pipe("M 948,340 L 760,340 L 760,520", color=LIME, arrow=True)
d.txt(750, 515, "4\"-LS-011", size=10, fill=SUB, anchor="end")
d.txt(1003, 360, "LS-009", size=9, fill=SUB)
# slaker -> transfer pump -> storage
d.pipe("M 1270,190 L 1270,238", color=LIME)
d.pipe("M 1248,260 L 1220,260", color=LIME, arrow=True)
# feeds to slaker
d.pipe("M 1250,98 L 1250,130", color=EQ, arrow=True, width=1.8)
d.pipe("M 1292,98 L 1292,130", color="#2a7f8f", arrow=True, width=1.8)
d.txt(1240, 94, "quicklime", size=9, fill=SUB, anchor="end")
d.txt(1300, 94, "raw water", size=9, fill=SUB)

# ---------------------------------------------------------------- internals / machines
d.agitator(800, 420, 640, tag="R1-1..R1-4")
d.agitator(1140, 160, 340, tag="AG-1")
d.txt(1182, 128, "JI-A1", size=9.5, fill=SUB)
# pit pump (submersible)
d.add('<circle cx="160" cy="760" r="22" fill="#ffffff" stroke="#343a46" stroke-width="1.6"/>')
d.txt(160, 765, "P", size=13, weight="bold", anchor="middle")
d.txt(255, 765, "PU-15 / PU-2", size=10.5, weight="bold")
# injection pump (progressive cavity)
d.add('<circle cx="970" cy="340" r="22" fill="#ffffff" stroke="#343a46" stroke-width="1.6"/>')
d.txt(970, 345, "PC", size=11, weight="bold", anchor="middle")
d.txt(970, 382, "INJECTION PUMP 1", size=9.5, weight="bold", anchor="middle")
d.txt(970, 396, "JI-S1", size=9.5, fill=SUB, anchor="middle")
# slaker transfer pump
d.add('<circle cx="1270" cy="260" r="22" fill="#ffffff" stroke="#343a46" stroke-width="1.6"/>')
d.txt(1270, 265, "P", size=12, weight="bold", anchor="middle")
d.txt(1270, 297, "STP", size=9.5, weight="bold", anchor="middle")

# VFDs and power
def vfd(x, y, tag):
    d.add(f'<rect x="{x}" y="{y}" width="60" height="30" fill="#ffffff" stroke="#343a46" stroke-width="1.4"/>')
    d.txt(x + 30, y + 13, "VFD", size=9, weight="bold", anchor="middle")
    d.txt(x + 30, y + 25, tag, size=9, anchor="middle")

vfd(70, 400, "SC-15")
d.lead(100, 430, 100, 760); d.lead(100, 760, 138, 760)
d.txt(70, 450, "SI-15", size=9.5, fill=SUB, anchor="end")
d.txt(70, 464, "JI-15", size=9.5, fill=SUB, anchor="end")
vfd(940, 205, "SC-S1")
d.lead(970, 235, 970, 318)
d.txt(1006, 230, "SI-S1", size=9.5, fill=SUB)
vfd(1305, 245, "SC-STP")
d.lead(1305, 260, 1292, 260)

# equipment tags
d.equip_tag(720, 655, "RX-1", "REACTOR 1", "30 m2, 20,000 USgal")
d.equip_tag(1140, 430, "STORAGE 1", "LIME SLURRY", "15 wt % Ca(OH)2")

# ---------------------------------------------------------------- signals
d.sig("M 468,370 L 100,370 L 100,400")            # FIC-1 -> SC-15
d.sig("M 490,418 L 490,392")                      # FIT-1 -> FIC-1
d.sig("M 640,338 L 640,237")                      # AE-12 -> AIC-12
d.sig("M 662,215 L 858,215")                      # AIC-12 -> FIC-11 (RSP)
d.txt(760, 208, "remote SP", size=9, fill=SUB, anchor="middle")
d.sig("M 880,263 L 880,237")                      # FIT-11 -> FIC-11
d.sig("M 902,215 L 940,215")                      # FIC-11 -> SC-S1
d.sig("M 1292,350 L 1335,350 L 1335,275")         # LIC-1 -> SC-STP

# ---------------------------------------------------------------- instruments (last)
for x, top in ((310, "PIT"), (370, "AIT"), (430, "TI")):
    d.lead(x, 462, x, 500)
    d.bubble(x, 440, top, "10", shared=True)
d.lead(490, 462, 490, 500)
d.bubble(490, 440, "FIT", "1")
d.bubble(490, 370, "FIC", "1", shared=True)
d.lead(560, 450, 600, 450)
d.bubble(560, 440, "LIT", "12", shared=True)
d.lead(250, 700, 298, 700)
d.bubble(320, 700, "LIT", "PIT", shared=True)
d.lead(640, 382, 640, 420)
d.bubble(640, 360, "AE", "12")
d.lead(705, 382, 705, 420)
d.bubble(705, 360, "AIT", "13", shared=True)
d.bubble(640, 215, "AIC", "12", shared=True)
d.bubble(880, 215, "FIC", "11", shared=True)
d.lead(880, 307, 880, 340)
d.bubble(880, 285, "FIT", "11")
d.lead(815, 307, 815, 340)
d.bubble(815, 285, "PIT", "11", shared=True)
d.lead(1025, 307, 1025, 340)
d.bubble(1025, 285, "DIT", "1", shared=True)
d.lead(1220, 350, 1248, 350)
d.bubble(1270, 350, "LIC", "1", shared=True)

# ---------------------------------------------------------------- notes and furniture
d.notes(960, 560, "DESIGN BASIS", [
    "AMD 625 m3/h at 14 degC, pH 2.8, acidity 27 meq/L to pH 10",
    "Reactor pH setpoint 10.0; residence time 6.6 min",
    "Lime slurry 4.3 m3/h, dose 0.85 kg CaO per m3",
    "Pit pumps 75 % speed, 45 m head; injection pump 39 %",
    "Storage 1 at 2.5 m, about 10 h of slurry",
])
d.notes(960, 700, "NOT SHOWN", [
    "Reactor 2 train, Storage 2, Injection Pump 2, annex",
    "Isolation, drain and relief valves; flushing water",
])
d.notes(330, 560, "CONTROL", [
    "AIC-12 (pH) is master to FIC-11 (slurry flow)",
    "FIC-1 sets feed rate on pit pump speed",
    "LIC-1 averages Storage 1 level",
])
d.legend([("AMD / treated water", d.BLUE, False), ("Lime slurry", LIME, False),
          ("Instrument signal", d.SIG, True), ("VFD power", EQ, False)], y=886)
d.revision("Rev A  conceptual, from KGS as-built M701/M702", y=910)

svg = d.save(os.path.join(HERE, "PFD.svg"))
try:
    render(svg, os.path.join(HERE, "PFD.png"), width=2800)
except Exception as exc:  # noqa: BLE001
    print("cairosvg render failed:", exc)
print("wrote", svg)

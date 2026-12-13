# Ruttan Mine WTP: process knowledge graph summary

Built from `ruttan_wtp.pdf` (2 sheets) by pid-to-kg 0.1.0 on 2026-12-13. The graph has 367 nodes and 532 edges; this summary covers equipment-level flow, instruments and control loops. Query `graph.duckdb` or `graph.json` for pipe-segment and valve detail.

| Equipment | Instruments | Valves & fittings | Pipe segments | Control loops | Off-page links |
|---|---|---|---|---|---|
| 34 | 71 | 78 | 126 | 38 | 10 |

## Sheets

| Page | Drawing | Title | Type |
|---|---|---|---|
| 50 | M701 | P&ID WATER TREATMENT PLANT | pid |
| 51 | M702 | P&ID PUMPING STATIONS | pid |

## Process flow (equipment to equipment)

Each line reads *upstream → downstream*, with the pipe lines and in-line items between them. Pipes, valves and instruments are collapsed; use `kg_query.py path` for the full route.

- **LIME TRUCK** → **S-1** (PORTABLE SLAKER S-1): lines 4"-L-001; through flexible hose, drain
- **S-1** (PORTABLE SLAKER S-1) → **SLAKER TRANSFER PUMP**: lines 4"-LS-013; through reducer, ball valve, reducer
- **SLAKER TRANSFER PUMP** → **STORAGE 2**: lines 4"-LS-005, 4"-LS-006; through drain, reducer, ball valve, check valve
- **SLAKER TRANSFER PUMP** → **STORAGE 1**: lines 4"-LS-005; through drain, reducer, ball valve, check valve
- **STORAGE 2** → **REACTOR 2**: lines 4"-LS-018
- **STORAGE 2** → **INJECTION PUMP 2**: lines 4"-LS-010; through ball valve, check valve
- **STORAGE 1** → **PU-9** (PU-9 STORAGE TRANSFER PUMP): lines 4"-LS-007; through ball valve, reducer
- **STORAGE 1** → **REACTOR 1**: lines 4"-LS-017
- **STORAGE 1** → **INJECTION PUMP 1**: lines 4"-LS-009; through ball valve, check valve
- **REACTOR 2** → **MILL POND**: lines 14"-TW-002; crosses sheets
- **INJECTION PUMP 2** → **REACTOR 2**: lines 4"-LS-012; through reducer, sample point, sample point, sample point
- **PU-9** (PU-9 STORAGE TRANSFER PUMP) → **STORAGE 2**: lines 4"-LS-008; through reducer, check valve
- **REACTOR 1** → **MILL POND**: lines 14"-TW-001; crosses sheets
- **INJECTION PUMP 1** → **REACTOR 1**: lines 4"-LS-011; through reducer, check valve, strainer
- **MILL POND** → **BREHAUT LAKE (FUTURE)**: lines 14"-TW-004
- **MILL POND** → **RUTTAN LAKE**: lines 14"-TW-004
- **RUTTAN OPEN PIT** → **PU-15** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit))
- **RUTTAN OPEN PIT** → **PU-14** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit))
- **RUTTAN OPEN PIT** → **PU-2** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit))
- **RUTTAN OPEN PIT** → **PU-1** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit))
- **PU-15** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **TO RUTTAN OPEN PIT (surge relief discharge)**: lines 6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003, 2"-CTW-005; through reducer, reducer, gate valve, relief valve
- **PU-15** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **REACTOR 1**: lines 6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003, 14"-CTW-003 / 10"-CTW-003; through reducer, reducer, reducer, FE-1; crosses sheets
- **PU-14** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **TO RUTTAN OPEN PIT (surge relief discharge)**: lines 6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004, 2"-CTW-006; through reducer, reducer, gate valve, relief valve
- **PU-14** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **REACTOR 2**: lines 6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004, 14"-CTW-004 / 10"-CTW-004; through reducer, reducer, reducer, FE-2; crosses sheets
- **PU-2** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **TO RUTTAN OPEN PIT (surge relief discharge)**: lines 6"-CTW-008 / 8"-CTW-009, 6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003, 2"-CTW-005; through reducer, reducer, gate valve, relief valve
- **PU-2** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **REACTOR 1**: lines 6"-CTW-008 / 8"-CTW-009, 6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003, 14"-CTW-003 / 10"-CTW-003; through reducer, reducer, reducer, FE-1; crosses sheets
- **PU-1** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **TO RUTTAN OPEN PIT (surge relief discharge)**: lines 6"-CTW-007 / 8"-CTW-010, 6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004, 2"-CTW-006; through reducer, reducer, gate valve, relief valve
- **PU-1** (SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit)) → **REACTOR 2**: lines 6"-CTW-007 / 8"-CTW-010, 6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004, 14"-CTW-004 / 10"-CTW-004; through reducer, reducer, reducer, FE-2; crosses sheets
- **SILO (lime)** → **SCREW CONVEYOR (silo to slaker)**
- **SCREW CONVEYOR (silo to slaker)** → **S-1** (PORTABLE SLAKER S-1): through reducer
- **VENDOR SKID - MOBILE PUMP STATION** → **SLAKER TRANSFER PUMP**: lines 4"-RW-003, 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-007, 4"-LS-013; through gate valve, ball valve, check valve, strainer, drain, reducer, ball valve, flexible hose, ball valve, reducer; crosses sheets
- **VENDOR SKID - MOBILE PUMP STATION** → **ANNEX TANK**: lines 4"-RW-003, 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 1 1/2"-RW-008; through gate valve, ball valve, check valve, strainer, drain, blind, ball valve, flexible hose; crosses sheets
- **VENDOR SKID - MOBILE PUMP STATION** → **S-1** (PORTABLE SLAKER S-1): lines 4"-RW-003, 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-XXX; through gate valve, ball valve, check valve, strainer, drain, blind, ball valve; crosses sheets
- **ANNEX TANK** → **Annex in-line unit (horizontal vessel with motor, HS-A5)**: through reducer
- **Annex in-line unit (horizontal vessel with motor, HS-A5)** → **EXPANSION TANK**: through relief valve, reducer, drain, gate valve, flexible hose
- **Annex in-line unit (horizontal vessel with motor, HS-A5)** → **ANNEX S.N.V.**: through relief valve, reducer, pressure regulator, gate valve
- **RAW WATER POND** → **PU-4** (PUMP PU-4 (Pumping Station 2)): lines 4"-RW-002; through check valve
- **RAW WATER POND** → **PU-3** (PUMP PU-3 (Pumping Station 2, in sea can)): lines 4"-RW-001; through check valve
- **PU-4** (PUMP PU-4 (Pumping Station 2)) → **SLAKER TRANSFER PUMP**: lines 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-007, 4"-LS-013; through check valve, gate valve, ball valve, check valve, strainer, drain, reducer, ball valve, flexible hose, ball valve, reducer; crosses sheets
- **PU-4** (PUMP PU-4 (Pumping Station 2)) → **ANNEX TANK**: lines 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 1 1/2"-RW-008; through check valve, gate valve, ball valve, check valve, strainer, drain, blind, ball valve, flexible hose; crosses sheets
- **PU-4** (PUMP PU-4 (Pumping Station 2)) → **S-1** (PORTABLE SLAKER S-1): lines 4"-RW-005, 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-XXX; through check valve, gate valve, ball valve, check valve, strainer, drain, blind, ball valve; crosses sheets
- **PU-3** (PUMP PU-3 (Pumping Station 2, in sea can)) → **SLAKER TRANSFER PUMP**: lines 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-007, 4"-LS-013; through check valve, ball valve, check valve, strainer, drain, reducer, ball valve, flexible hose, ball valve, reducer; crosses sheets
- **PU-3** (PUMP PU-3 (Pumping Station 2, in sea can)) → **ANNEX TANK**: lines 4"-RW-004 / 4"-RW-006, 4"-RW-006, 1 1/2"-RW-008; through check valve, ball valve, check valve, strainer, drain, blind, ball valve, flexible hose; crosses sheets
- **PU-3** (PUMP PU-3 (Pumping Station 2, in sea can)) → **S-1** (PORTABLE SLAKER S-1): lines 4"-RW-004 / 4"-RW-006, 4"-RW-006, 4"-RW-XXX; through check valve, ball valve, check valve, strainer, drain, blind, ball valve; crosses sheets

Drains, vents and overflows (not process flow):
- VENT TO OUTDOORS ← S-1

## Equipment

| Tag | Kind | Description | Fed by | Feeds | Status | Sheets |
|---|---|---|---|---|---|---|
| AG-1 | agitator | AGITATOR AG-1 |  |  |  | M701 |
| AG-2 | agitator | AGITATOR AG-2 |  |  |  | M701 |
| ANNEX TANK | tank | ANNEX TANK | PU-3, PU-4, VENDOR SKID - MOBILE PUMP STATION | Annex in-line unit (horizontal vessel with motor, HS-A5) |  | M701 |
| Annex in-line unit (horizontal vessel with motor, HS-A5) | other | Annex in-line unit (horizontal vessel with motor, HS-A5) | ANNEX TANK | ANNEX S.N.V., EXPANSION TANK |  | M701 |
| EXPANSION TANK | vessel | EXPANSION TANK | Annex in-line unit (horizontal vessel with motor, HS-A5) |  |  | M701 |
| INJECTION PUMP 1 | positive_displacement_pump | INJECTION PUMP 1 | STORAGE 1 | REACTOR 1 |  | M701 |
| INJECTION PUMP 2 | positive_displacement_pump | INJECTION PUMP 2 | STORAGE 2 | REACTOR 2 |  | M701 |
| MILL POND | pond | MILL POND | REACTOR 1, REACTOR 2 | BREHAUT LAKE (FUTURE), RUTTAN LAKE |  | M702 |
| PU-1 | pump | SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit) | RUTTAN OPEN PIT | REACTOR 2, TO RUTTAN OPEN PIT (surge relief discharge) |  | M702 |
| PU-14 | pump | SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit) | RUTTAN OPEN PIT | REACTOR 2, TO RUTTAN OPEN PIT (surge relief discharge) |  | M702 |
| PU-15 | pump | SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit) | RUTTAN OPEN PIT | REACTOR 1, TO RUTTAN OPEN PIT (surge relief discharge) |  | M702 |
| PU-2 | pump | SUBMERSIBLE PUMP W/INTEGRAL CHECK VALVE (Pumping Station 1, Ruttan open pit) | RUTTAN OPEN PIT | REACTOR 1, TO RUTTAN OPEN PIT (surge relief discharge) |  | M702 |
| PU-3 | centrifugal_pump | PUMP PU-3 (Pumping Station 2, in sea can) | RAW WATER POND | ANNEX TANK, S-1, SLAKER TRANSFER PUMP |  | M702 |
| PU-4 | centrifugal_pump | PUMP PU-4 (Pumping Station 2) | RAW WATER POND | ANNEX TANK, S-1, SLAKER TRANSFER PUMP |  | M702 |
| PU-9 | positive_displacement_pump | PU-9 STORAGE TRANSFER PUMP | STORAGE 1 | STORAGE 2 |  | M701 |
| R1-1 | agitator | REACTOR 1 AGITATOR 1 |  |  |  | M701 |
| R1-2 | agitator | REACTOR 1 AGITATOR 2 |  |  |  | M701 |
| R1-3 | agitator | REACTOR 1 AGITATOR 3 |  |  |  | M701 |
| R1-4 | agitator | REACTOR 1 AGITATOR 4 |  |  |  | M701 |
| R2-1 | agitator | REACTOR 2 AGITATOR 1 |  |  |  | M701 |
| R2-2 | agitator | REACTOR 2 AGITATOR 2 |  |  |  | M701 |
| R2-3 | agitator | REACTOR 2 AGITATOR 3 |  |  |  | M701 |
| R2-4 | agitator | REACTOR 2 AGITATOR 4 |  |  |  | M701 |
| RAW WATER POND | pond | RAW WATER POND |  | PU-3, PU-4 |  | M702 |
| REACTOR 1 | reactor | REACTOR 1 | INJECTION PUMP 1, PU-15, PU-2, STORAGE 1 | MILL POND |  | M701 |
| REACTOR 2 | reactor | REACTOR 2 | INJECTION PUMP 2, PU-1, PU-14, STORAGE 2 | MILL POND |  | M701 |
| S-1 | mixer | PORTABLE SLAKER S-1 | LIME TRUCK, PU-3, PU-4, SCREW CONVEYOR (silo to slaker), VENDOR SKID - MOBILE PUMP STATION | SLAKER TRANSFER PUMP, VENT TO OUTDOORS |  | M701 |
| SCREW CONVEYOR (silo to slaker) | conveyor | SCREW CONVEYOR (silo to slaker) | SILO (lime) | S-1 |  | M701 |
| SILO (lime) | silo | SILO (lime) |  | SCREW CONVEYOR (silo to slaker) |  | M701 |
| SLAKER TRANSFER PUMP | positive_displacement_pump | SLAKER TRANSFER PUMP | PU-3, PU-4, S-1, VENDOR SKID - MOBILE PUMP STATION | STORAGE 1, STORAGE 2 |  | M701 |
| STORAGE 1 | agitated_tank | STORAGE 1 | SLAKER TRANSFER PUMP | INJECTION PUMP 1, PU-9, REACTOR 1 |  | M701 |
| STORAGE 2 | agitated_tank | STORAGE 2 | PU-9, SLAKER TRANSFER PUMP | INJECTION PUMP 2, REACTOR 2 |  | M701 |
| VENDOR SKID - MOBILE PUMP STATION | package_unit | VENDOR SKID - MOBILE PUMP STATION |  | ANNEX TANK, S-1, SLAKER TRANSFER PUMP |  | M702 |
| VIBRATORY BIN DISCHARGER | feeder | VIBRATORY BIN DISCHARGER |  |  |  | M701 |

## Instruments

Location is where the instrument senses the process. Pipe locations read `line (upstream item -> downstream item)`.

| Tag | Variable | Function | Mounted | Senses | Loop |
|---|---|---|---|---|---|
| AE-12 | analysis | element | field | REACTOR 1 |  |
| AE-22 | analysis | element | field | REACTOR 2 |  |
| FE-1 | flow | element | field | in-line on 14"-CTW-003 / 10"-CTW-003 (reducer -> REACTOR 1) | F-1 |
| FE-2 | flow | element | field | in-line on 14"-CTW-004 / 10"-CTW-004 (reducer -> REACTOR 2) | F-2 |
| FIT-1 | flow | transmitter | field | in-line on 14"-CTW-003 / 10"-CTW-003 (reducer -> REACTOR 1) | F-1 |
| FIT-2 | flow | transmitter | field | in-line on 14"-CTW-004 / 10"-CTW-004 (reducer -> REACTOR 2) | F-2 |
| HS-14A | hand | hand_switch | field |  | H-14 |
| HS-14B | hand | hand_switch | main_panel |  | H-14 |
| HS-15A | hand | hand_switch | field |  | H-15 |
| HS-15B | hand | hand_switch | main_panel |  | H-15 |
| HS-1A | hand | hand_switch | field |  | H-1 |
| HS-1B | hand | hand_switch | main_panel |  | H-1 |
| HS-2A | hand | hand_switch | field |  | H-2 |
| HS-2B | hand | hand_switch | main_panel |  | H-2 |
| HS-5 | hand | hand_switch | field |  | H-5 |
| HS-9 | hand | hand_switch | field |  | H-9 |
| HS-A1 | hand | hand_switch | field |  | H-A1 |
| HS-A2 | hand | hand_switch | field |  | H-A2 |
| HS-A5 | hand | hand_switch | field |  | H-A5 |
| HS-C1 | hand | hand_switch | field |  | H-C1 |
| HS-P3 | hand | hand_switch | field |  | H-P3 |
| HS-P4 | hand | hand_switch | field |  | H-P4 |
| HS-R11 | hand | hand_switch | field |  | H-R11 |
| HS-R12 | hand | hand_switch | field |  | H-R12 |
| HS-R13 | hand | hand_switch | field |  | H-R13 |
| HS-R14 | hand | hand_switch | field |  | H-R14 |
| HS-R21 | hand | hand_switch | field |  | H-R21 |
| HS-R22 | hand | hand_switch | field |  | H-R22 |
| HS-R23 | hand | hand_switch | field |  | H-R23 |
| HS-R24 | hand | hand_switch | field |  | H-R24 |
| HS-S1 | hand | hand_switch | field |  | H-S1 |
| HS-S2 | hand | hand_switch | field |  | H-S2 |
| HS-S2#2 | hand | hand_switch | field |  | H-S2#2 |
| HS-V1 | hand | hand_switch | field |  | H-V1 |
| LT-1 | level | transmitter | field | STORAGE 1 |  |
| LT-2 | level | transmitter | field | STORAGE 2 |  |
| PI (untagged) | pressure | indicator | field | 2"-CTW-005 (gate valve -> relief valve) |  |
| PI-A1 | pressure | indicator | field | line (reducer -> pressure regulator) |  |
| PI-A2 | pressure | indicator | field | line (pressure regulator -> gate valve) |  |
| SC-1 | speed/frequency | controller | field |  | S-1 |
| SC-14 | speed/frequency | controller | field |  | S-14 |
| SC-15 | speed/frequency | controller | field |  | S-15 |
| SC-2 | speed/frequency | controller | field |  | S-2 |
| SK-1 | speed/frequency | controller | main_panel |  | S-1 |
| SK-14 | speed/frequency | controller | main_panel |  | S-14 |
| SK-15 | speed/frequency | controller | main_panel |  | S-15 |
| SK-2 | speed/frequency | controller | main_panel |  | S-2 |
| XC-14A | unclassified | controller | local_panel |  | X-14 |
| XC-14B | unclassified | controller | main_panel |  | X-14 |
| XC-15A | unclassified | controller | local_panel |  | X-15 |
| XC-15B | unclassified | controller | main_panel |  | X-15 |
| XC-1A | unclassified | controller | local_panel |  | X-1 |
| XC-1B | unclassified | controller | main_panel |  | X-1 |
| XC-2A | unclassified | controller | local_panel |  | X-2 |
| XC-2B | unclassified | controller | main_panel |  | X-2 |
| YAX-14A | event/state | alarm | main_panel |  | Y-14 |
| YAX-15A | event/state | alarm | main_panel |  | Y-15 |
| YAX-1A | event/state | alarm | main_panel |  | Y-1 |
| YAX-2A | event/state | alarm | main_panel |  | Y-2 |
| YI-14B | event/state | indicator | main_panel |  | Y-14 |
| YI-15B | event/state | indicator | main_panel |  | Y-15 |
| YI-1B | event/state | indicator | main_panel |  | Y-1 |
| YI-2B | event/state | indicator | main_panel |  | Y-2 |
| YSX-14A | event/state | switch | field | PU-14 | X-14, Y-14 |
| YSX-14B | event/state | switch | field | PU-14 | X-14, Y-14 |
| YSX-15A | event/state | switch | field | PU-15 | X-15, Y-15 |
| YSX-15B | event/state | switch | field | PU-15 | X-15, Y-15 |
| YSX-1A | event/state | switch | field | PU-1 | X-1, Y-1 |
| YSX-1B | event/state | switch | field | PU-1 | X-1, Y-1 |
| YSX-2A | event/state | switch | field | PU-2 | X-2, Y-2 |
| YSX-2B | event/state | switch | field | PU-2 | X-2, Y-2 |

## Control loops

| Loop | Type | Sensor(s) | Controller(s) | Final element(s) | Description |
|---|---|---|---|---|---|
| F-1 | monitoring | FE-1, FIT-1 |  |  | Monitoring loop F-1 (flow). Sensed by FE-1, FIT-1 (in-line on 14"-CTW-003 / 10"-CTW-003 (reducer -> REACTOR 1)). |
| F-2 | monitoring | FE-2, FIT-2 |  |  | Monitoring loop F-2 (flow). Sensed by FE-2, FIT-2 (in-line on 14"-CTW-004 / 10"-CTW-004 (reducer -> REACTOR 2)). |
| H-1 | monitoring |  |  |  | Monitoring loop H-1 (hand). |
| H-14 | monitoring |  |  |  | Monitoring loop H-14 (hand). |
| H-15 | monitoring |  |  |  | Monitoring loop H-15 (hand). |
| H-2 | monitoring |  |  |  | Monitoring loop H-2 (hand). |
| H-5 | manual |  |  | S-1 | Manual loop H-5 (hand). Acts on S-1. |
| H-9 | manual |  |  | PU-9 | Manual loop H-9 (hand). Acts on PU-9. |
| H-A1 | manual |  |  | AG-1 | Manual loop H-A1 (hand). Acts on AG-1. |
| H-A2 | manual |  |  | AG-2 | Manual loop H-A2 (hand). Acts on AG-2. |
| H-A5 | manual |  |  | Annex in-line unit (horizontal vessel with motor, HS-A5) | Manual loop H-A5 (hand). Acts on Annex in-line unit (horizontal vessel with motor, HS-A5). |
| H-C1 | manual |  |  | SCREW CONVEYOR (silo to slaker) | Manual loop H-C1 (hand). Acts on SCREW CONVEYOR (silo to slaker). |
| H-P3 | manual |  |  | PU-3 | Manual loop H-P3 (hand). Acts on PU-3. |
| H-P4 | manual |  |  | PU-4 | Manual loop H-P4 (hand). Acts on PU-4. |
| H-R11 | manual |  |  | R1-1 | Manual loop H-R11 (hand). Acts on R1-1. |
| H-R12 | manual |  |  | R1-2 | Manual loop H-R12 (hand). Acts on R1-2. |
| H-R13 | manual |  |  | R1-3 | Manual loop H-R13 (hand). Acts on R1-3. |
| H-R14 | manual |  |  | R1-4 | Manual loop H-R14 (hand). Acts on R1-4. |
| H-R21 | manual |  |  | R2-1 | Manual loop H-R21 (hand). Acts on R2-1. |
| H-R22 | manual |  |  | R2-2 | Manual loop H-R22 (hand). Acts on R2-2. |
| H-R23 | manual |  |  | R2-3 | Manual loop H-R23 (hand). Acts on R2-3. |
| H-R24 | manual |  |  | R2-4 | Manual loop H-R24 (hand). Acts on R2-4. |
| H-S1 | manual |  |  | INJECTION PUMP 1 | Manual loop H-S1 (hand). Acts on INJECTION PUMP 1. |
| H-S2 | manual |  |  | INJECTION PUMP 2 | Manual loop H-S2 (hand). Acts on INJECTION PUMP 2. |
| H-S2#2 | manual |  |  | SLAKER TRANSFER PUMP | Manual loop H-S2#2 (hand). Acts on SLAKER TRANSFER PUMP. |
| H-V1 | manual |  |  | VIBRATORY BIN DISCHARGER | Manual loop H-V1 (hand). Acts on VIBRATORY BIN DISCHARGER. |
| S-1 | control |  | SC-1, SK-1 | PU-1 | Control loop S-1 (speed/frequency). Controlled by SC-1, SK-1 (field, main_panel). Acts on PU-1. Cascade master: sets the setpoint of X-1. Cascade slave of X-1. |
| S-14 | control |  | SC-14, SK-14 | PU-14 | Control loop S-14 (speed/frequency). Controlled by SC-14, SK-14 (field, main_panel). Acts on PU-14. Cascade master: sets the setpoint of X-14. Cascade slave of X-14. |
| S-15 | control |  | SC-15, SK-15 | PU-15 | Control loop S-15 (speed/frequency). Controlled by SC-15, SK-15 (field, main_panel). Acts on PU-15. Cascade master: sets the setpoint of X-15. Cascade slave of X-15. |
| S-2 | control |  | SC-2, SK-2 | PU-2 | Control loop S-2 (speed/frequency). Controlled by SC-2, SK-2 (field, main_panel). Acts on PU-2. Cascade master: sets the setpoint of X-2. Cascade slave of X-2. |
| X-1 | control | YSX-1A, YSX-1B | XC-1A, XC-1B |  | Control loop X-1 (unclassified). Sensed by YSX-1A, YSX-1B (PU-1). Controlled by XC-1A, XC-1B (local_panel, main_panel). Cascade master: sets the setpoint of S-1. Cascade slave of S-1. |
| X-14 | control | YSX-14A, YSX-14B | XC-14A, XC-14B |  | Control loop X-14 (unclassified). Sensed by YSX-14A, YSX-14B (PU-14). Controlled by XC-14A, XC-14B (local_panel, main_panel). Cascade master: sets the setpoint of S-14. Cascade slave of S-14. |
| X-15 | control | YSX-15A, YSX-15B | XC-15A, XC-15B |  | Control loop X-15 (unclassified). Sensed by YSX-15A, YSX-15B (PU-15). Controlled by XC-15A, XC-15B (local_panel, main_panel). Cascade master: sets the setpoint of S-15. Cascade slave of S-15. |
| X-2 | control | YSX-2A, YSX-2B | XC-2A, XC-2B |  | Control loop X-2 (unclassified). Sensed by YSX-2A, YSX-2B (PU-2). Controlled by XC-2A, XC-2B (local_panel, main_panel). Cascade master: sets the setpoint of S-2. Cascade slave of S-2. |
| Y-1 | monitoring | YSX-1A, YSX-1B |  |  | Monitoring loop Y-1 (event/state). Sensed by YSX-1A, YSX-1B (PU-1). |
| Y-14 | monitoring | YSX-14A, YSX-14B |  |  | Monitoring loop Y-14 (event/state). Sensed by YSX-14A, YSX-14B (PU-14). |
| Y-15 | monitoring | YSX-15A, YSX-15B |  |  | Monitoring loop Y-15 (event/state). Sensed by YSX-15A, YSX-15B (PU-15). |
| Y-2 | monitoring | YSX-2A, YSX-2B |  |  | Monitoring loop Y-2 (event/state). Sensed by YSX-2A, YSX-2B (PU-2). |

## Off-page connections

| Sheet | Connector | Direction | Other drawing | Linked to |
|---|---|---|---|---|
| M701 | CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS | in | M702 | CONTAMINATED WATER M701 (M702) |
| M701 | CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS | in | M702 | CONTAMINATED WATER M701 (M702) |
| M701 | RAW WATER M702 | in | M702 | RAW WATER M701 (M702) |
| M701 | TREATED WATER M702 | out | M702 | TREATED WATER M701 (M702) |
| M701 | TREATED WATER M702 | out | M702 | TREATED WATER M701 (M702) |
| M702 | CONTAMINATED WATER M701 | out | M701 | CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS (M701) |
| M702 | CONTAMINATED WATER M701 | out | M701 | CONTAMINATED WATER M702 FROM OPEN PIT SUBMERSIBLE PUMPS (M701) |
| M702 | RAW WATER M701 | out | M701 | RAW WATER M702 (M701) |
| M702 | TREATED WATER M701 | in | M701 | TREATED WATER M702 (M701) |
| M702 | TREATED WATER M701 | in | M701 | TREATED WATER M702 (M701) |

## Data quality

0 errors, 2 warnings and 7 informational items; see `qa_report.md`. Every node carries `confidence` and the sheet region it was read from (`provenance`). This graph was machine-extracted from drawings and must be verified by a qualified engineer before use in design, operations or safety work.

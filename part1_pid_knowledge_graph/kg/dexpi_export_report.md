# DEXPI export report

**Status: VALID, WITH MAPPING WARNINGS**

`graph.dexpi.xml` is the DEXPI 2.0.1 native XML export of this build.

| Check | Result |
|---|---|
| Official XSD | passed |
| DEXPI metamodel (classes, properties, multiplicity, types, references) | passed |
| DEXPI objects written | 1019 |
| Source graph QA errors | 0 |
| `graph.json` SHA-256 | `6ada068473e2fd6f372bb5a4ad773de5abc5814de0417156d6175cb435b30f76` |
| `graph.dexpi.xml` SHA-256 | `d1026b1d6c7b89c20f49cf51c57350d7e17805b920b92547a8f15dfeb0584e65` |

This is a semantic export: plant objects, connectivity and instrumentation, with no drawing graphics, so CAD tools will not redraw it as a P&ID. It is machine-extracted, is not a certified DEXPI export, and needs engineering review before use in design, operations or safety work. Confidence scores and drawing provenance stay in `graph.json`.

## Coverage

| Outcome | Nodes | Edges |
|---|---|---|
| Mapped directly | 217 | 122 |
| Represented in a different structure | 148 | 324 |
| Omitted, derivable from the export | 0 | 77 |
| Not represented | 2 | 9 |
| **Total** | **367** | **532** |

## Objects added to satisfy the DEXPI model

These were not read from the drawings.

| Object | Count |
|---|---|
| InstrumentNozzle | 8 |
| PipeTee | 22 |
| ProcessNozzle | 58 |

## Mapping warnings

### `cascade_role_implicit` (8)

The controller signal is exported, but the master/slave cascade role is not explicit.

`S-1 -> X-1`, `S-14 -> X-14`, `S-15 -> X-15`, `S-2 -> X-2`, `X-1 -> S-1`, `X-14 -> S-14`, `X-15 -> S-15`, `X-2 -> S-2`

### `equipment_actuation_by_tag` (24)

DEXPI has no direct link from a signal to this equipment. The target is identified by tag only.

`R1-1`, `R1-2`, `R1-3`, `R1-4`, `R2-1`, `R2-2`, `R2-3`, `R2-4`, `AG-1`, `AG-2`, `INJECTION PUMP 1`, `INJECTION PUMP 2`, `SLAKER TRANSFER PUMP`, `S-1`, `PU-9`, `VIBRATORY BIN DISCHARGER`, `SCREW CONVEYOR (silo to slaker)`, `Annex in-line unit (horizontal vessel with motor, HS-A5)`, `PU-1`, `PU-2`, `PU-14`, `PU-15`, `PU-3`, `PU-4`

### `flow_direction_inferred` (22)

Flow direction was inferred, not drawn. DEXPI records it as a normal direction.

`L24 [1/2] -> reducer`, `reducer -> L24 [2/2]`, `L26 [1/4] -> drain`, `drain -> L26 [2/4]`, `L26 [2/4] -> gate valve`, `gate valve -> L26 [3/4]`, `L26 [3/4] -> flexible hose`, `flexible hose -> L26 [4/4]`, `ANNEX TANK -> L24 [1/2]`, `L24 [2/2] -> Annex in-line unit (horizontal vessel with motor, HS-A5)`, `L25 [3/5] -> L26 [1/4]`, `L26 [4/4] -> EXPANSION TANK`, `RUTTAN OPEN PIT -> L1`, `L1 -> PU-1`, `RUTTAN OPEN PIT -> L2`, `L2 -> PU-2`, `RUTTAN OPEN PIT -> L3`, `L3 -> PU-14`, `RUTTAN OPEN PIT -> L4`, `L4 -> PU-15`, `VENDOR SKID - MOBILE PUMP STATION -> 4"-RW-003`, `4"-RW-003 -> 4"-RW-005 [2/3]`

### `junction_synthesized` (22)

A tee or coupling was added where lines join. Its position along the pipe is not known.

`4"-LS-005 [3/5] -> 4"-LS-006 [1/3]`, `4"-RW-006 [5/7] -> 4"-RW-007 [1/5]`, `4"-RW-007 [5/5] -> 4"-LS-013 [3/4]`, `4"-RW-006 [6/7] -> 4"-RW-XXX [1/2]`, `4"-RW-006 [6/7] -> 1 1/2"-RW-008 [1/3]`, `L25 [3/5] -> L26 [1/4]`, `4"-LS-017 -> L27`, `4"-LS-018 -> L28`, `4"-LS-007 [2/3] -> L29`, `4"-LS-008 [3/3] -> L32`, `6"-CTW-008 / 8"-CTW-009 [3/3] -> 6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003 [3/3]`, `6"-CTW-007 / 8"-CTW-010 [3/3] -> 6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004 [3/3]`, `6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003 [3/3] -> L9`, `6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003 [3/3] -> L10`, `6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004 [3/3] -> L11`, `6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004 [1/3] -> L12`, `6"-CTW-007 / 8"-CTW-007 / 14" upper header / 14"-CTW-003 [3/3] -> 2"-CTW-005 [1/3]`, `6"-CTW-009 / 8"-CTW-008 / 14" lower header / 14"-CTW-004 [3/3] -> 2"-CTW-006 [1/3]`, `4"-RW-005 [3/3] -> 4"-RW-004 / 4"-RW-006 [2/2]`, `4"-RW-003 -> 4"-RW-005 [2/3]`, `14"-TW-003 -> L24`, `14"-TW-004 -> L25`

### `loop_type_not_represented` (30)

The loop is exported, but its type is not.

`F-1 (monitoring)`, `F-2 (monitoring)`, `H-1 (monitoring)`, `H-14 (monitoring)`, `H-15 (monitoring)`, `H-2 (monitoring)`, `H-5 (manual)`, `H-9 (manual)`, `H-A1 (manual)`, `H-A2 (manual)`, `H-A5 (manual)`, `H-C1 (manual)`, `H-P3 (manual)`, `H-P4 (manual)`, `H-R11 (manual)`, `H-R12 (manual)`, `H-R13 (manual)`, `H-R14 (manual)`, `H-R21 (manual)`, `H-R22 (manual)`, `H-R23 (manual)`, `H-R24 (manual)`, `H-S1 (manual)`, `H-S2 (manual)`, `H-S2#2 (manual)`, `H-V1 (manual)`, `Y-1 (monitoring)`, `Y-14 (monitoring)`, `Y-15 (monitoring)`, `Y-2 (monitoring)`

### `mounting_not_represented` (7)

The mounting relationship could not be written.

`R1-2 on REACTOR 1`, `R1-3 on REACTOR 1`, `R1-4 on REACTOR 1`, `R2-2 on REACTOR 2`, `R2-3 on REACTOR 2`, `R2-4 on REACTOR 2`, `VIBRATORY BIN DISCHARGER on SILO (lime)`

### `nozzle_synthesized` (23)

Nozzles were added because DEXPI connects pipes and instruments to nozzles. They were not read from the drawing.

`REACTOR 1`, `REACTOR 2`, `STORAGE 1`, `INJECTION PUMP 1`, `STORAGE 2`, `INJECTION PUMP 2`, `PU-9`, `S-1`, `SLAKER TRANSFER PUMP`, `SILO (lime)`, `SCREW CONVEYOR (silo to slaker)`, `ANNEX TANK`, `Annex in-line unit (horizontal vessel with motor, HS-A5)`, `EXPANSION TANK`, `PU-1`, `PU-2`, `PU-14`, `PU-15`, `RAW WATER POND`, `PU-3`, `PU-4`, `VENDOR SKID - MOBILE PUMP STATION`, `MILL POND`

### `sensing_location_coarsened` (3)

The sensing point is recorded on the line segment, not the exact tap.

`PI-A1 on L25 [3/5] (exact tap is in graph.json)`, `PI-A2 on L25 [4/5] (exact tap is in graph.json)`, `PI (untagged) on 2"-CTW-005 [2/3] (exact tap is in graph.json)`

### `sheet_not_represented` (2)

Sheet identity and title-block data are not in the semantic export. See graph.json.

`M701`, `M702`

### `signal_type_not_represented` (4)

DEXPI has no value for this signal medium.

`XC-1B -> XC-1A (software)`, `XC-2B -> XC-2A (software)`, `XC-14B -> XC-14A (software)`, `XC-15B -> XC-15A (software)`

### `status_not_represented` (3)

Status is not exported, so this item looks like normal plant equipment.

`BREHAUT LAKE (FUTURE) (future)`, `L24 (future)`, `L25 (future)`

### `unclassified_component` (2)

No DEXPI class fits. Exported as the extension class UnclassifiedPipingComponent, which other tools may not recognize.

`sample point (kind: sample_point)`, `drain (kind: drain)`

### `unclassified_equipment` (2)

No DEXPI class fits. Exported as the extension class UnclassifiedEquipment, which other tools may not recognize.

`Annex in-line unit (horizontal vessel with motor, HS-A5) (kind: other)`, `VENDOR SKID - MOBILE PUMP STATION (kind: package_unit)`

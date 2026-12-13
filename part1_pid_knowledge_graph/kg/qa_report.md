# QA report: Ruttan Mine WTP

Generated 2026-12-13T16:37:58+00:00 by pid-to-kg 0.1.0.

**0 errors, 2 warnings, 7 info.**

Errors must be fixed in the page extraction files before the graph is trusted. Warnings are things to re-check on the drawing (the *Re-check* column names the tiles). Info items are for the record.

| Severity | Code | Count |
|---|---|---|
| warning | `duplicate_tag` | 1 |
| warning | `possible_missed_tags` | 1 |
| info | `inferred_flow_direction` | 1 |
| info | `loop_no_sensor` | 4 |
| info | `low_confidence` | 2 |

## Details

| Severity | Page | Code | Item | Message | Re-check |
|---|---|---|---|---|---|
| warning | 50 | `duplicate_tag` | HS-S2#2 | tag 'HS-S2' is used by more than one item on this sheet; the copy 'HS-S2b' was kept separate as 'HS-S2#2' | r2c3 |
| warning | 51 | `possible_missed_tags` |  | 1 tags found by text_layer are not in the graph: LAYOUT-1 |  |
| info |  | `inferred_flow_direction` |  | 22 flow edges have inferred (not drawn) direction |  |
| info |  | `loop_no_sensor` | LOOP:S-1 | control loop S-1 has a controller but no sensor |  |
| info |  | `loop_no_sensor` | LOOP:S-14 | control loop S-14 has a controller but no sensor |  |
| info |  | `loop_no_sensor` | LOOP:S-15 | control loop S-15 has a controller but no sensor |  |
| info |  | `loop_no_sensor` | LOOP:S-2 | control loop S-2 has a controller but no sensor |  |
| info |  | `low_confidence` | LOOP:H-A5 | H-A5 was read with confidence 0.55 |  |
| info | 50 | `low_confidence` | P50.ANNEX-UNIT | Annex in-line unit (horizontal vessel with motor, HS-A5) was read with confidence 0.55 | r2c4, r3c4 |

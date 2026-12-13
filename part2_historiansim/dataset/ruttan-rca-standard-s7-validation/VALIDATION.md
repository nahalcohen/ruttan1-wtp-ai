# Validation: ruttan-rca-standard-s7

## Checks

- `historiansim check-plant ruttan_lime_reactor`: stages 1-5 pass.
  - Design point is an equilibrium; every pump speed 39-75 % at design.
  - All four loops settle a 3 % setpoint step (AIC-12 overshoot 1 %).
  - All 20 causes move their documented evidence; all symptom classes separable.
- 90-day generation (seed 7): 17/17 battery checks pass, including recipe,
  no_range_clamping, dataset_layout and no_answer_leak.
- Physics review: every episode plotted in `plots/`. The evidence moves as the
  answer key says and the rule-out tags stay flat.

## Blind test

A fresh agent given only the challenge copy (no answer key, no code) found all
9 fault events, raised no false positives, and correctly classified both
operator moves and two stuck-reading artifacts.

Score: 25 / 27 points, 8 of 9 causes correct, median start error 0.8 h.

| Event | Cause | Blind diagnosis | Judged |
|---|---|---|---|
| EP-001 | Injection Pump 1 stator wear | internal wear, growing slip | correct |
| EP-002 | Weak slurry from the slaker | slaker making weak slurry | correct |
| EP-003 | Pit pump vortexing | pit pump impeller wear | wrong |
| EP-004 | Feed line scale | scale in 10"-CTW-003 | correct |
| EP-005 | AE-12 drifting low | AE-12 drifting low | correct |
| EP-006 | Slaker transfer pump failure | transfer pump not delivering | correct |
| EP-007 | AG-1 degraded | AG-1 mechanical failure | correct |
| EP-008 | FIT-1 reading low | FIT-1 drifting low | correct |
| EP-009 | AIC-12 in manual | AIC-12 left in manual | correct |

EP-003 is the agent's miss, not the data's: `SI-15` hunts strongly through
the whole episode with `JI-15` scatter widened, while the agent worked from
hourly means and saw only a 2 % step in speed. Impeller wear would also have
raised motor power, which stayed flat.

## Fixes made during validation

- pH master AIC-12 retuned (kc 0.012 to 0.04, Ti 600 to 300 s): the slow loop
  let pH sag 0.05 during a slurry-strength change documented as pH-flat.
- Storage 1 level loop retuned (it cycled on a setpoint step).
- True values of `CALC-DOSE` and `CALC-PUMPEFF` added to the model signals.
- Storage 1 outlet nozzle at 0.15 m above the floor, and a bidirectional
  range on FIT-11, so an emptied tank no longer clamps at a range limit.
- RC-E2 short name changed to `agitator_degraded` so the plain word
  "agitator" in the plant description is not flagged as a leak.

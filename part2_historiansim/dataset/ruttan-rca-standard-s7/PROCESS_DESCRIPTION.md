# RX-1 Ruttan Lime Neutralisation Reactor: Process Description

This document describes the RX-1 unit, its control system and its
instrumentation, and explains how to read the historian data supplied
with it. It contains what an engineer needs to interpret the data from
first principles: equipment, physical relationships, control strategy,
how every tag and calculated value is defined, and how the instruments
and historian behave normally.

The record covers 90 days of continuous operation and includes
several abnormal events. This document describes only the plant and how
to read its data. It does not say what goes wrong, so it can be given to
someone working the data blind. The events and their root causes are
listed in `FAULT_ANSWER_KEY.md`.

## Contents

1. Service and product requirements
2. Equipment and process flow
3. Design basis
4. Process physics
5. Control strategy
6. Instrumentation and tag list
7. Calculated (DCS) tags
8. Instrument and historian behaviour
9. Utilities and external influences
10. Neighbouring equipment in the extract
11. Data files

## 1. Service and product requirements

Reactor 1 (RX-1) is the first of two parallel neutralisation trains at the
Ruttan Mine Site water treatment plant in northern Manitoba. It treats acid
mine drainage (AMD) pumped from the flooded Ruttan open pit with hydrated
lime slurry. Raising the pH to about 10 converts the dissolved iron,
aluminium, zinc, copper and manganese to hydroxides, which leave with the
overflow and settle in the downstream ponds before discharge.

Target: reactor pH 10.0, held within about +/-0.3. Below
about 9.3 zinc and copper are not fully precipitated; above about 10.5 lime is
wasted and magnesium precipitation adds sludge. The plant runs seasonally,
late May to mid-October.

## 2. Equipment and process flow

**Feed.** Two submersible pumps in the pit (PU-15 and PU-2 on the upper
header, on a common VFD SC-15) lift the water through risers to the
10"-CTW-003 line and on to the plant. FIC-1 sets the feed rate with FIT-1.

**Reactor RX-1.** An agitated open tank of 30 m2 (20,000 USgal) with
four agitators. It overflows a weir at 2.10 m to the 14"-TW-001 gravity line.
Lime slurry enters below the surface near the feed inlet.

**Lime system.** Quicklime from the silo is slaked in slaker S-1 and pumped
by the slaker transfer pump to Storage 1, an agitated tank (AG-1) of
16.6 m2. Injection Pump 1, a progressive cavity pump on VFD SC-S1,
draws slurry from Storage 1 through 4"-LS-009 and delivers it through
4"-LS-011 to the reactor.

## 3. Design basis

| Quantity | Design value |
|---|---|
| AMD feed | 625 m3/h at 14 degC |
| Feed pH | 2.8 |
| Feed acidity to pH 10 | 27.3 meq/L |
| Feed conductivity | 3000 uS/cm |
| Reactor level / volume | 2.31 m / 69 m3 |
| Residence time | 6.6 min |
| Lime slurry | 15 wt % Ca(OH)2, 1091 kg/m3 |
| Slurry flow | 4.30 m3/h |
| Lime dose | 0.85 kg CaO per m3 treated |
| Lime dissolved in the reactor | about 90 % |
| Storage 1 level / hold-up | 2.5 m / about 10 h of slurry |
| Pit pump total head | 45 m (38 m static) |
| Pit pump speed / power | 75 % / 110 kW |
| Injection pump speed | 39 % |

## 4. Process physics

**Neutralisation chemistry.** The feed's acidity is a stack of buffers that
lime consumes one after another as the pH rises:

| Component | meq/L | Consumed around pH |
|---|---|---|
| free acid | 1 | below 3 |
| Fe(III) | 6 | 3.3 |
| Al | 4.5 | 5 |
| Fe(II)/Zn/Cu | 12 | 7.8 |
| Mn | 2 | 9.2 |
| Mg | 6 | 10.2 |

The titration curve is steep where no buffer acts and flat inside a buffer.
At the operating point the Mn and Mg buffers keep it moderate: 2 % less
dissolved lime gives pH 9.90, 2 % more gives pH 10.09. Further
below target the curve becomes much steeper, so a lime shortfall that
crosses pH 9 makes the pH fall quickly.

**Lime dissolution.** Hydrated lime dissolves with a time constant of about
45 s at 14 degC, faster in warmer water. With a residence time of
6.6 min, about 10 % of the lime fed leaves undissolved in the overflow.
The lime need per cubic metre therefore depends on how quickly the lime
dissolves as well as on the water.

**Reactor level.** Flow over the weir goes as the head over the crest to the
power 1.5, so the level moves only a few centimetres with throughput.

**Pit pumps.** The pump pair delivers head `H0 N^2 - b Q^2` at speed fraction
`N`; the system needs the static lift from the pit surface to the plant plus
line friction going as Q^2. At fixed flow the speed rises when the pit level
falls. The header pressure `PIT-10` sits at the pit rim, so it reflects the
friction of the line from the rim to the plant and the small remaining lift,
not the pit level.

**Injection pump.** A progressive cavity pump delivers its displacement times
speed, less a slip that grows with discharge pressure. Flow per percent of
speed is therefore nearly constant. Discharge pressure is the lift into the
reactor plus friction in 4"-LS-011.

**Storage 1.** About 10 h of hold-up. A change in the slaker's product reaches
the injection pump smoothed and delayed by the tank.

## 5. Control strategy

| Loop | Measures | Moves | Notes |
|---|---|---|---|
| FIC-1 | feed flow FIT-1 | pit pump VFD SC-15 | sets throughput |
| AIC-12 | reactor pH AE-12 | FIC-11 setpoint | master, deliberately slow |
| FIC-11 | slurry flow FIT-11 | Injection Pump 1 VFD SC-S1 | cascade slave |
| LIC-1 | Storage 1 level LT-1 | slaker transfer pump VFD | averaging level control |

AIC-12 writes 0-100 % of output as a slurry flow setpoint of
0-11 m3/h. It is tuned slowly because the titration curve
steepens sharply below the operating point. Because it holds the pH, a
change in how much lime the water needs, or in how much base each cubic
metre of slurry carries, shows up in the slurry flow and its setpoint, not
in the pH. LIC-1 is loose: Storage 1 is a surge tank and its level is allowed
to move.

## 6. Instrumentation and tag list

Every RX-1 tag in the historian. Ranges are the transmitter calibrated
ranges; readings are clamped to them. The *transport delay* is the pure
time delay between the vessel and the measurement point.

| Tag | Description | Units | Range | Instrument class | Transport delay | Notes |
|---|---|---|---|---|---|---|
| `FIC-1.PV` | AMD feed flow to Reactor 1, FIT-1 | m3/h | 0 - 1500 | flow | - | AMD feed flow to Reactor 1, magnetic flowmeter FE-1 / FIT-1 on 10"-CTW-003 at the plant. Controlled variable of FIC-1. |
| `FIC-1.SP` | AMD feed flow setpoint | m3/h | 0 - 1500 | status | - | Operator-entered feed rate: this sets the treatment rate of the train. |
| `FIC-1.OP` | Pit pump VFD SC-15 speed demand | % | 0 - 100 | valve | - | Speed demand to the pit pump VFD SC-15. |
| `FIC-1.MODE` | AMD feed flow to Reactor 1, FIT-1 controller mode | - | 0 - 2 | status | - | Controller mode (0 MAN, 1 AUTO, 2 CAS). Normal: 1. |
| `AIC-12.PV` | Reactor 1 pH, AE-12 | pH | 0 - 14 | ph | - | Reactor 1 pH from probe AE-12, temperature compensated. Controlled variable of AIC-12. |
| `AIC-12.SP` | Reactor 1 pH setpoint | pH | 0 - 14 | status | - | Operator-entered pH setpoint. |
| `AIC-12.OP` | pH controller output (lime slurry flow demand) | % | 0 - 100 | valve | - | Master output, 0-100 %, written to FIC-11 as its setpoint (section 5). |
| `AIC-12.MODE` | Reactor 1 pH, AE-12 controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 1. |
| `FIC-11.PV` | Lime slurry flow to Reactor 1, FIT-11 | m3/h | -1 - 12 | flow | - | Lime slurry flow, magnetic flowmeter FIT-11 on 4"-LS-011. |
| `FIC-11.SP` | Lime slurry flow setpoint | m3/h | -1 - 12 | status | - | Remote setpoint from AIC-12 when in cascade. |
| `FIC-11.OP` | Injection Pump 1 VFD SC-S1 speed demand | % | 0 - 100 | valve | - | Speed demand to the Injection Pump 1 VFD SC-S1. |
| `FIC-11.MODE` | Lime slurry flow to Reactor 1, FIT-11 controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 2 (CAS). |
| `LIC-1.PV` | Storage 1 level, LT-1 | m | 0 - 5 | level | - | Storage 1 level, LT-1. |
| `LIC-1.SP` | Storage 1 level setpoint | m | 0 - 5 | status | - | Operator-entered Storage 1 level setpoint. |
| `LIC-1.OP` | Slaker transfer pump VFD speed demand | % | 0 - 100 | valve | - | Speed demand to the slaker transfer pump VFD. |
| `LIC-1.MODE` | Storage 1 level, LT-1 controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 1. |
| `SI-15` | Pit pump PU-15 / PU-2 VFD speed feedback | % | 0 - 100 | valve | - | Speed feedback from the pit pump VFD (both duty pumps run at the same speed). |
| `SI-S1` | Injection Pump 1 VFD speed feedback | % | 0 - 100 | valve | - | Speed feedback from the Injection Pump 1 VFD. |
| `SI-STP` | Slaker transfer pump VFD speed feedback | % | 0 - 100 | valve | - | Speed feedback from the slaker transfer pump VFD. |
| `PIT-10` | AMD header pressure at pit rim, 10"-CTW-003 | bar(g) | 0 - 3 | pressure | - | Pressure on the 10"-CTW-003 header at the pit rim, downstream of the riser check valves. |
| `AIT-10` | AMD feed conductivity | uS/cm | 0 - 10000 | temperature | - | Conductivity of the AMD feed at the plant inlet, referenced to 25 degC. |
| `TI-10` | AMD feed temperature | degC | -5 - 35 | temperature | - | AMD feed temperature at the plant inlet. |
| `LIT-PIT` | Open pit water elevation | m | 255 - 275 | level | - | Open pit water surface elevation, geodetic metres. |
| `JI-15` | Pit pump pair motor power | kW | 0 - 250 | power | - | Total motor power of the running pit pumps, from the VFD. |
| `AIT-13` | Reactor 1 pH, second probe | pH | 0 - 14 | ph | - | Reactor 1 pH, second probe in its own holder on the opposite side of the tank. Indication only. |
| `TI-12` | Reactor 1 temperature (pH probe element) | degC | -5 - 35 | temperature | - | Reactor 1 temperature from the element in the AE-12 probe body. |
| `LIT-12` | Reactor 1 level | m | 0 - 3.5 | level | - | Reactor 1 level. The tank overflows a weir to 14"-TW-001, so the level is the weir crest plus the head of water over it. |
| `PIT-11` | Injection Pump 1 discharge pressure, 4"-LS-011 | bar(g) | 0 - 4 | pressure | - | Injection Pump 1 discharge pressure on 4"-LS-011. |
| `DIT-1` | Lime slurry density, Storage 1 outlet | kg/m3 | 1000 - 1300 | level | - | Lime slurry density on the Storage 1 outlet line 4"-LS-009, upstream of the injection pump. |
| `JI-S1` | Injection Pump 1 motor power | kW | 0 - 15 | power | - | Injection Pump 1 motor power, from the VFD. |
| `JI-A1` | Storage 1 agitator AG-1 motor power | kW | 0 - 15 | power | - | Storage 1 agitator AG-1 motor power. |
| `TI-901` | Ambient temperature | degC | -40 - 40 | temperature | - | Ambient air temperature at the water treatment plant. |

Valve positions and controller outputs are in percent of travel or
output. Mode tags are integers. Setpoint tags are written by the DCS.

## 7. Calculated (DCS) tags

The DCS computes these every scan from the *measured* values of the tags
above. It has no other knowledge of the process, so a calculated tag
inherits any error in its inputs. They are historised and compressed
like any other tag.

| Tag | Units | Definition |
|---|---|---|
| `CALC-DOSE` | kg/m3 | Lime dose: `FIC-11.PV x DIT-1 x w x 0.757 / FIC-1.PV`, `w = (1 - 1000 / DIT-1) / (1 - 1000 / 2240)` |
| `CALC-PUMPEFF` | % | Injection pump volumetric efficiency: `100 x FIC-11.PV / (11.4 x SI-S1 / 100)` |

Interpretation notes:

- `CALC-DOSE` converts the measured slurry flow to kg CaO per m3 of water,
  using the slurry density `DIT-1` to infer its solids content. It inherits
  the errors of three meters.
- `CALC-PUMPEFF` compares the measured slurry flow with the pump's
  displacement at the measured speed. A healthy pump at design pressure
  reads about 97 %.

## 8. Instrument and historian behaviour

### 8.1 Measurement characteristics by instrument class

Every transmitter adds the lag and noise of its class. The noise wanders
smoothly over the correlation time shown, as real transmitter noise does,
and readings are rounded to the transmitter's digital resolution. Figures
are fractions of the tag's span.

| Class | Sensor lag | Noise (1 sigma) | Noise correlation time | Resolution | Typical calibration drift | Update | Historian deadband |
|---|---|---|---|---|---|---|---|
| calculated | - | inherited | inherited | - | inherited | every scan | 0.40 % |
| flow | 2 s | 0.60 % | 25 s | 0.024 % | 0.0040 %/day | every scan | 0.40 % |
| level | 8 s | 0.22 % | 90 s | 0.024 % | 0.0120 %/day | every scan | 0.30 % |
| ph | 20 s | 0.18 % | 120 s | 0.024 % | 0.0200 %/day | every scan | 0.20 % |
| power | 4 s | 0.70 % | 45 s | 0.024 % | 0.0020 %/day | every scan | 0.40 % |
| pressure | 1.5 s | 0.40 % | 18 s | 0.024 % | 0.0030 %/day | every scan | 0.40 % |
| status (SP, MODE) | - | - | - | - | - | on change | on change |
| temperature | 45 s | 0.12 % | 240 s | 0.024 % | 0.0020 %/day | every scan | 0.15 % |
| valve | 3 s | 0.06 % | 30 s | 0.098 % | - | every scan | 0.20 % |

- **Flow** readings are noisy and fast: the meters see real turbulence.
- **Temperature** readings are smooth and slow because the thermowell
  filters the process. `temperature_slow` is the heavy bulk-vessel
  thermowell.
- **Level** readings wander slowly, and each level transmitter's
  calibration drifts slowly and independently.
- **pH probes** `AIC-12.PV` and `AIT-13` respond in about 20 s and drift
  slowly between calibrations, so the two normally differ by a few hundredths.
- **Motor powers** come from the drives and carry load ripple.
- **Valve positions and controller outputs** are clean, with a
  resolution of about 0.1 % of travel.
- Each transmitter has a small, slowly varying calibration offset of its
  own. Two instruments measuring the same thing therefore agree closely
  but not exactly, and the small gap between them can wander by a few
  tenths of a percent of span over months.

### 8.2 Data quality

- The `quality` field is **0 = good, 1 = uncertain, 2 = bad**.
- Each tag is served by one of several DCS I/O nodes (column `dcs_node` in
  `tags.csv`). Communication outages of a few minutes up to about
  1.5 hours occur occasionally; every tag on the affected node is marked
  bad for the same interval. In the long-format file the value recorded
  against a bad sample is not meaningful. In the regular grid bad samples
  are `NaN`.
- Isolated single-sample spikes occur occasionally on transmitters.
- A transmitter can occasionally stop updating and repeat its last
  reading for minutes to hours while still reporting good quality. A
  stuck reading stores no new values in the compressed record, so on a
  tag that normally moves it shows as a gap in `historian_10s.parquet` and as a
  straight line in the 60 s grid, which interpolates between stored points.
- These data-quality artifacts are a normal property of historian data
  and are not, in themselves, process events.

### 8.3 Historian compression

Analog tags are stored with swinging-door compression, each with its own
deadband (column `compression_deadband_pct` in `tags.csv`, percent of
span). A value is stored only when the signal departs from the line
through the last stored points by more than the deadband. As a result
**every tag has its own irregular timestamps** and there is no shared time
axis. Status tags (modes, operator setpoints) are stored only when they
change. The cascade setpoint `FIC-11.SP`, which changes every scan, is
compressed as an analog tag.

## 9. Utilities and external influences

**Ambient temperature** (`TI-901`). Follows the season, a daily cycle and
multi-day weather swings.

**Feed water.** The pit surface water is at about 14 degC and follows the
weather heavily damped, roughly 0.25 degC per degC of ambient departure.
Its acidity varies by about +/-1.5 % over hours to days with
stratification in the pit and inflow; the conductivity follows it.

**Lime.** The slaker's product varies by about +/-0.2 wt % from
batch to batch, and quicklime reactivity varies slightly from truck to truck.

**Pit level.** Wanders slowly by a few tenths of a metre about EL 265 m.

Warmer water dissolves lime faster, so the lime dose has a slight seasonal
and daily pattern with no change in the water chemistry.

## 10. Neighbouring equipment in the extract

The historian extract also contains tags from other equipment on the same
historian (60 tags in total, identified by the `unit` column of `tags.csv`):

- `CW-*`: Cooling water skid (CW-SKID), 5 control loops
- `N2-*`: Nitrogen header (N2-HDR), 4 control loops
- `SD-*`: Surge drum (SD-101), 4 control loops
- `AIR-*`: Instrument air (IA-SKID), 3 control loops

These units are not connected to RX-1 by any process stream or
utility other than sharing the same weather. Deciding which tags bear on a
given question is part of the analysis.

## 11. Data files

| File | Content |
|---|---|
| `historian_10s.parquet` | The full record at the 10 s DCS scan, stored the way a plant historian stores it: one row per stored value, with columns `tag`, `timestamp` (UTC), `value` and `quality`. Each tag keeps a value only when it changes by more than its deadband, so every tag has its own timestamps. |
| `historian_60s.parquet` | The same data on a regular 1-minute grid: a `timestamp` column and one column per tag, filled in by straight-line interpolation between the stored values. Bad-quality samples are blank (`NaN`). Easiest file to open in Excel-style tools or pandas. |
| `tags.csv` | Tag dictionary: description, units, range, instrument class, role (PV/SP/OP/MODE/IND/CALC), loop, DCS node, transport delay, compression deadband, sensor lag, update period, owning unit. |
| `PROCESS_DESCRIPTION.md` | This document. |
| `FAULT_ANSWER_KEY.md` | The abnormal events in the record, their timing and their root causes. |

- The record starts at 2024-03-01 00:00 plant local time (America/Chicago) and runs for 90 days.
- **All timestamps are UTC.** Plant local time is US Central
  (America/Chicago); the period includes the spring daylight-saving change. Daily
  cycles in ambient and the feed water temperature follow local time.
- The DCS scans every 10 s.
- The first 14 days of the record are normal, steady operation and can be
  used as a reference for normal behaviour.

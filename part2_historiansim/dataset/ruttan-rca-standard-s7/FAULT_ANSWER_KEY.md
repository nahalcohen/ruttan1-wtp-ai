# RX-1: fault answer key

This file lists every abnormal event in the dataset: when it started and ended, its root cause, and the tags that show it. The other files (the two historian files, `tags.csv` and `PROCESS_DESCRIPTION.md`) describe only the plant. To use the dataset as a blind test, give someone those files without this one.

## Summary

- **Record:** 2024-03-01 06:00 to 2024-05-30 06:00 UTC, 90 days at a 10 s scan.
- **Normal operation first:** the first 14 days contain no faults and no operator moves. Use them to learn what normal looks like.
- **Faults:** 9, each with a different root cause. No root cause, failure mechanism or failed component appears twice.
- **Operator actions:** 2 deliberate changes (listed below). The unit responds normally to them. They are not faults.
- **One event at a time:** every event has at least 2 days of normal operation before and after it. Nothing else changes underneath an event: no slow degradation, no maintenance, and no stuck transmitters on unit tags within a day of any event.
- **Normal background behaviour, not faults:** weather-driven swings, slow pH probe calibration drift (the gap between the two reactor pH probes wanders by a few hundredths over the record), DCS node communication outages (flagged bad quality), single-sample spikes, and occasional stuck readings away from the events. The process description covers all of these.
- **Every root cause can be worked out** from the historian data, `tags.csv` and `PROCESS_DESCRIPTION.md`.

## Events (UTC)

| ID | Start | End | Duration | Root cause | Category | Difficulty |
|---|---|---|---|---|---|---|
| **EP-001** | 2024-03-15 21:18 | 2024-03-22 00:13 | 6.1 d | Injection Pump 1 stator wear | process equipment | Medium |
| **EP-002** | 2024-03-24 00:13 | 2024-03-30 07:49 | 6.3 d | Weak slurry from the slaker | external disturbance or utility | Medium |
| **EP-003** | 2024-04-01 07:49 | 2024-04-05 03:17 | 3.8 d | Pit pump vortexing | external disturbance or utility | Medium |
| BEN-001 | 2024-04-07 05:22 | 2024-04-08 00:01 | 18.7 h | Not a fault: operator raised the reactor pH setpoint on purpose | operator action | - |
| **EP-004** | 2024-04-10 01:50 | 2024-04-15 06:29 | 5.2 d | Scale in the 10"-CTW-003 feed line | process equipment | Medium |
| **EP-005** | 2024-04-18 02:20 | 2024-04-23 16:21 | 5.6 d | pH probe AE-12 drifting low | instrument | Medium |
| **EP-006** | 2024-04-25 16:21 | 2024-04-26 07:44 | 15.4 h | Slaker transfer pump failure | process equipment | Easy |
| BEN-002 | 2024-04-28 22:39 | 2024-04-30 15:28 | 40.8 h | Not a fault: operator raised the treatment rate on purpose | operator action | - |
| **EP-007** | 2024-05-03 09:24 | 2024-05-06 02:28 | 2.7 d | Storage 1 agitator AG-1 degraded | process equipment | Medium |
| **EP-008** | 2024-05-11 16:30 | 2024-05-17 20:52 | 6.2 d | Feed magmeter FIT-1 reading low | instrument | Hard |
| **EP-009** | 2024-05-20 14:34 | 2024-05-21 10:34 | 20.0 h | AIC-12 left in manual | control system / operation | Easy |

Start is when the cause began acting on the unit; end is when it was removed. Many faults develop gradually, so their effects take time to show (see the next table), and the plant takes a little while to settle after the end.

## When each fault becomes visible

| ID | Root cause | First visible after start | First tag to move | Simple 3-sigma alarm after start |
|---|---|---|---|---|
| EP-001 | Injection Pump 1 stator wear | 0.2 h | `JI-S1` | 12.1 h |
| EP-002 | Weak slurry from the slaker | 0.0 h | `FIC-11.SP` | 7.0 h |
| EP-003 | Pit pump vortexing | 0.0 h | `FIC-1.OP` | 1.3 h |
| EP-004 | Scale in the 10"-CTW-003 feed line | 0.1 h | `FIC-11.SP` | 16.1 h |
| EP-005 | pH probe AE-12 drifting low | 0.0 h | `FIC-11.SP` | 50.9 h |
| EP-006 | Slaker transfer pump failure | 0.0 h | `LIC-1.OP` | 0.1 h |
| EP-007 | Storage 1 agitator AG-1 degraded | 0.0 h | `JI-A1` | 0.3 h |
| EP-008 | Feed magmeter FIT-1 reading low | 0.0 h | `FIC-11.SP` | 12.2 h |
| EP-009 | AIC-12 left in manual | 0.0 h | `AIC-12.MODE` | 9.6 h |

*First visible* is the earliest time any RX-1 tag moves away from where it would have been without the fault, for 30 minutes or more. It is the soonest anyone could notice. *Simple 3-sigma alarm* is when a per-tag high/low limit set on the first 14 days would first trip, ignoring trips the fault-free plant would also have had at that moment. A long gap between the two columns means the control system is hiding the fault.

## Fault details

### EP-001: Injection Pump 1 stator wear

| | |
|---|---|
| **Root cause** | Injection Pump 1 stator wear |
| **Failed item** | Injection Pump 1 |
| **Category** | process equipment |
| **Start / end (UTC)** | 2024-03-15 21:18 / 2024-03-22 00:13 |
| **Severity / difficulty** | moderate / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** The elastomer stator of the progressive cavity pump wears, so more slurry slips back past the rotor. FIC-11 runs the pump faster to hold the flow.

**How to diagnose it from the data.** The slurry flow `FIC-11.PV` holds its setpoint while the pump speed `SI-S1` climbs over about a week, so `CALC-PUMPEFF` falls. Discharge pressure `PIT-11` is unchanged, so the line is not restricting the pump, and the dose `CALC-DOSE` and pH are unchanged, so the flowmeter is telling the truth. The pump is slipping internally: the stator is worn.

**Other causes with the same first symptom, and ruled out by the data:** scaled slurry line; slurry flowmeter reading low.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `SI-S1` | Injection Pump 1 VFD speed feedback | rises | +6.05 % | The pump runs faster for the same flow (confirms the cause; rules out slurry magmeter fit-11 reading low). |
| `CALC-PUMPEFF` | Injection Pump 1 volumetric efficiency, measured flow over displacement | falls | -13.4 % | Less slurry per revolution. |
| `PIT-11` | Injection Pump 1 discharge pressure, 4"-LS-011 | flat | -0.000977 bar(g) | Discharge pressure normal (rules out lime scale building in 4"-ls-011). |
| `CALC-DOSE` | Lime dose, kg CaO per m3 of AMD treated | flat | -0.000669 kg/m3 | The lime delivered is unchanged (rules out slurry magmeter fit-11 reading low). |

### EP-002: Weak slurry from the slaker

| | |
|---|---|
| **Root cause** | Weak slurry from the slaker |
| **Failed item** | slaker S-1 |
| **Category** | external disturbance or utility |
| **Start / end (UTC)** | 2024-03-24 00:13 / 2024-03-30 07:49 |
| **Severity / difficulty** | moderate / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** The slaker makes thinner slurry (low lime feed from the screw, or too much slaking water). It reaches the reactor through the 10 h hold-up of Storage 1, so the slurry density falls slowly and the pH controller makes up the difference with more volume.

**How to diagnose it from the data.** pH holds, and the slurry flow `FIC-11.PV` and its setpoint climb by 15 % or so over a day or two. The density `DIT-1` at the Storage 1 outlet falls over the same period, slowly, because the tank holds about ten hours of slurry. Once the density is used, the dose `CALC-DOSE` is unchanged: the reactor is receiving the same lime, carried in more water. Feed conductivity and the second pH probe are normal. The slaker is making weak slurry.

**Other causes with the same first symptom, and ruled out by the data:** feed acidity increase; pH probe drift; hard-burned lime.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `DIT-1` | Lime slurry density, Storage 1 outlet | falls | -16.4 kg/m3 | The slurry leaving Storage 1 is less dense (confirms the cause; rules out feed acidity increase, ph probe ae-12 drifting low, hard-burned lime, slow dissolution). |
| `FIC-11.SP` | Lime slurry flow setpoint | rises | +0.994 m3/h | More slurry volume for the same lime. |
| `CALC-DOSE` | Lime dose, kg CaO per m3 of AMD treated | flat | -0.0678 kg/m3 | The CaO delivered per cubic metre is unchanged (rules out feed acidity increase, ph probe ae-12 drifting low, hard-burned lime, slow dissolution). |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | The water is unchanged (rules out feed acidity increase). |
| `AIT-13` | Reactor 1 pH, second probe | flat | -0.0103 pH | Both probes agree (rules out ph probe ae-12 drifting low). |

### EP-003: Pit pump vortexing

| | |
|---|---|
| **Root cause** | Pit pump vortexing |
| **Failed item** | pit pump suction |
| **Category** | external disturbance or utility |
| **Start / end (UTC)** | 2024-04-01 07:49 / 2024-04-05 03:17 |
| **Severity / difficulty** | moderate / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** With low submergence the pit pumps draw air through a surface vortex. Their head fluctuates and FIC-1 hunts the speed to hold the flow.

**How to diagnose it from the data.** The pit pump speed `SI-15` and power `JI-15` start to hunt with a period of about 20 minutes while feed flow is held. Conductivity, slurry density and the injection pump are steady. The disturbance is entering at the pit pumps themselves: the pumps are losing head intermittently, the signature of air drawn in at the suction.

**Other causes with the same first symptom, and ruled out by the data:** agitator degraded; acidity pulsing; suction blockage.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `SI-15` | Pit pump PU-15 / PU-2 VFD speed feedback | erratic | +2.83 % | The pump speed hunts (confirms the cause; rules out storage 1 agitator ag-1 degraded, feed acidity pulsing, injection pump 1 suction partly blocked). |
| `JI-15` | Pit pump pair motor power | erratic | -4.58 kW | Power follows the speed. |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | The water is steady (rules out feed acidity pulsing). |
| `DIT-1` | Lime slurry density, Storage 1 outlet | flat | +0.0992 kg/m3 | Slurry steady (rules out storage 1 agitator ag-1 degraded). |
| `SI-S1` | Injection Pump 1 VFD speed feedback | flat | +0.151 % | Injection pump steady (rules out injection pump 1 suction partly blocked). |

### EP-004: Scale in the 10"-CTW-003 feed line

| | |
|---|---|
| **Root cause** | Scale in the 10"-CTW-003 feed line |
| **Failed item** | 10"-CTW-003 feed line |
| **Category** | process equipment |
| **Start / end (UTC)** | 2024-04-10 01:50 / 2024-04-15 06:29 |
| **Severity / difficulty** | moderate / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** Iron and gypsum scale builds inside the feed line from the pit to the plant, raising its friction. The pumps make more head for the same flow.

**How to diagnose it from the data.** Feed flow holds while pump speed and power rise over several days, and the header pressure `PIT-10` rises with them. Pit level is unchanged. A higher pressure at the header means either more resistance downstream or more flow. The reactor level `LIT-12` over the weir and the lime demand are unchanged, so the flow really is the same. The line has scaled.

**Other causes with the same first symptom, and ruled out by the data:** pit drawdown; impeller wear; feed flowmeter reading low.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `PIT-10` | AMD header pressure at pit rim, 10"-CTW-003 | rises | +0.289 bar(g) | More friction downstream of the header (confirms the cause; rules out open pit drawdown, pit pump impeller wear). |
| `LIT-12` | Reactor 1 level | flat | -0.000854 m | The reactor overflows the same flow (rules out feed magmeter fit-1 reading low). |
| `LIT-PIT` | Open pit water elevation | flat | +0 m | Pit level normal (rules out open pit drawdown). |
| `SI-15` | Pit pump PU-15 / PU-2 VFD speed feedback | rises | +2.34 % | Pumps run faster. |

### EP-005: pH probe AE-12 drifting low

| | |
|---|---|
| **Root cause** | pH probe AE-12 drifting low |
| **Failed item** | AE-12 |
| **Category** | instrument |
| **Start / end (UTC)** | 2024-04-18 02:20 / 2024-04-23 16:21 |
| **Severity / difficulty** | subtle / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** Lime coating on the glass membrane of the control probe makes it read low. AIC-12 sees a pH below setpoint and adds lime until the false reading is back on target, so the real pH climbs above 10 and lime is wasted.

**How to diagnose it from the data.** `AIC-12.PV` sits on 10.0 throughout, but the second probe `AIT-13` in the same tank creeps up to about 10.3 over several days. The lime dose `CALC-DOSE` rises over the same days with the feed conductivity `AIT-10` and slurry density `DIT-1` unchanged, so nothing about the water or the slurry explains the extra lime. More lime in unchanged water must raise the pH, which is what `AIT-13` shows. The control probe AE-12 is reading low.

**Other causes with the same first symptom, and ruled out by the data:** feed acidity increase; weak slurry; hard-burned lime.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `AIT-13` | Reactor 1 pH, second probe | rises | +0.205 pH | The second probe reads higher and higher than AE-12 (confirms the cause; rules out feed acidity increase, weak slurry from the slaker, hard-burned lime, slow dissolution). |
| `AIC-12.PV` | Reactor 1 pH, AE-12 | flat | -0.00342 pH | The control reading sits on setpoint. |
| `CALC-DOSE` | Lime dose, kg CaO per m3 of AMD treated | rises | +0.0432 kg/m3 | More CaO per cubic metre, really added (rules out weak slurry from the slaker). |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | The water is unchanged (rules out feed acidity increase). |
| `DIT-1` | Lime slurry density, Storage 1 outlet | flat | +0.0732 kg/m3 | Slurry strength normal (rules out weak slurry from the slaker). |

### EP-006: Slaker transfer pump failure

| | |
|---|---|
| **Root cause** | Slaker transfer pump failure |
| **Failed item** | slaker transfer pump |
| **Category** | process equipment |
| **Start / end (UTC)** | 2024-04-25 16:21 / 2024-04-26 07:44 |
| **Severity / difficulty** | obvious / Easy |
| **Controlled variables stay on setpoint** | no |

**What happened.** The pump that fills Storage 1 from the slaker loses its capacity (worn or blocked impeller). Storage 1 drains over hours with LIC-1 at full output, and once it is empty the injection pump loses suction and lime stops.

**How to diagnose it from the data.** Storage 1 level `LIC-1.PV` starts falling while the transfer pump speed `SI-STP` runs to 100 %: the tank is not being filled. Hours later, as the level reaches the suction, slurry flow and reactor pH collapse together. The transfer pump has failed.

**Other causes with the same first symptom, and ruled out by the data:** injection pump trip; AIC-12 in manual.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `LIC-1.PV` | Storage 1 level, LT-1 | falls | -2.38 m | Storage 1 drains (confirms the cause; rules out aic-12 left in manual, injection pump 1 drive trip, ph probe ae-12 reading high (step), acid slug from the pit). |
| `SI-STP` | Slaker transfer pump VFD speed feedback | rises | +57 % | The level controller runs the transfer pump flat out. |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | No change in the water (rules out acid slug from the pit). |

### EP-007: Storage 1 agitator AG-1 degraded

| | |
|---|---|
| **Root cause** | Storage 1 agitator AG-1 degraded |
| **Failed item** | Storage 1 agitator AG-1 |
| **Category** | process equipment |
| **Start / end (UTC)** | 2024-05-03 09:24 / 2024-05-06 02:28 |
| **Severity / difficulty** | moderate / Medium |
| **Controlled variables stay on setpoint** | yes |

**What happened.** AG-1 loses pumping (worn or broken blade). Solids settle in Storage 1 and the slurry drawn from the outlet varies in strength, so the lime delivered per cubic metre of slurry swings and the reactor pH cycles.

**How to diagnose it from the data.** Reactor pH begins to cycle over a couple of hours and the slurry flow setpoint swings to chase it. The slurry density `DIT-1` cycles with the same period while the feed conductivity and the pit pumps are steady, so the lime strength is what varies. Agitator power `JI-A1` has dropped. Storage 1 is no longer being kept in suspension.

**Other causes with the same first symptom, and ruled out by the data:** pit pump vortexing; acidity pulsing; suction blockage.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `JI-A1` | Storage 1 agitator AG-1 motor power | falls | -1.95 kW | The agitator draws less power (confirms the cause; rules out pit pump vortexing, feed acidity pulsing, injection pump 1 suction partly blocked). |
| `DIT-1` | Lime slurry density, Storage 1 outlet | erratic | -21.8 kg/m3 | Slurry strength at the outlet swings (confirms the cause). |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | The water is steady (rules out feed acidity pulsing). |
| `SI-15` | Pit pump PU-15 / PU-2 VFD speed feedback | flat | +0 % | Pit pumps steady (rules out pit pump vortexing). |

### EP-008: Feed magmeter FIT-1 reading low

| | |
|---|---|
| **Root cause** | Feed magmeter FIT-1 reading low |
| **Failed item** | FIT-1 |
| **Category** | instrument |
| **Start / end (UTC)** | 2024-05-11 16:30 / 2024-05-17 20:52 |
| **Severity / difficulty** | subtle / Hard |
| **Controlled variables stay on setpoint** | yes |

**What happened.** FIT-1 reads low (electrode coating). FIC-1 holds the false reading on setpoint, so the real feed flow rises, and with it the friction, the reactor level over the weir and the lime demand.

**How to diagnose it from the data.** Feed flow holds its setpoint while the pump speed `SI-15`, power `JI-15` and header pressure `PIT-10` all rise. On their own these look like a scaled line. But the reactor level `LIT-12` has also risen a little, which only more flow over the weir can do, and the lime slurry setpoint has risen with the feed conductivity unchanged, so more water is arriving. The dose `CALC-DOSE`, computed on the meter's flow, rises. FIT-1 is reading low.

**Other causes with the same first symptom, and ruled out by the data:** pit drawdown; impeller wear; feed line scale.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `LIT-12` | Reactor 1 level | rises | +0.0094 m | More water really crossing the weir (confirms the cause; rules out open pit drawdown, pit pump impeller wear, scale in the 10"-ctw-003 feed line). |
| `PIT-10` | AMD header pressure at pit rim, 10"-CTW-003 | rises | +0.0879 bar(g) | More flow, more friction. |
| `FIC-11.SP` | Lime slurry flow setpoint | rises | +0.332 m3/h | More water needs more lime (confirms the cause; rules out scale in the 10"-ctw-003 feed line). |
| `LIT-PIT` | Open pit water elevation | flat | +0 m | Pit level normal (rules out open pit drawdown). |

### EP-009: AIC-12 left in manual

| | |
|---|---|
| **Root cause** | AIC-12 left in manual |
| **Failed item** | AIC-12 |
| **Category** | control system / operation |
| **Start / end (UTC)** | 2024-05-20 14:34 / 2024-05-21 10:34 |
| **Severity / difficulty** | obvious / Easy |
| **Controlled variables stay on setpoint** | no |

**What happened.** Nothing is wrong with the plant. The pH controller was put in manual and left there, so the slurry flow setpoint is frozen and the reactor pH wanders with the water.

**How to diagnose it from the data.** Reactor pH starts to wander a few tenths away from 10 and does not come back. The mode tag `AIC-12.MODE` reads manual from the same moment, and the slurry flow setpoint `FIC-11.SP` is frozen while the pH drifts. Slurry is still flowing at that setpoint and the water is normal. The controller is simply not acting.

**Other causes with the same first symptom, and ruled out by the data:** injection pump trip; slaker transfer pump failure; probe error; acid slug.

**Evidence.** *Change* is the largest difference, during the event, between the measured tag and the same tag in a fault-free run with identical weather and noise, so it is the fault's own effect.

| Tag | Description | Expected | Change | What it tells you |
|---|---|---|---|---|
| `AIC-12.MODE` | Reactor 1 pH, AE-12 controller mode | steps | -1 - | The mode tag says MAN (confirms the cause; rules out injection pump 1 drive trip, slaker transfer pump failure, ph probe ae-12 reading high (step), acid slug from the pit). |
| `FIC-11.SP` | Lime slurry flow setpoint | frozen | -0.17 m3/h | The slurry flow setpoint stops moving while the pH drifts; the slurry flow loop itself keeps working (confirms the cause). |
| `AIC-12.PV` | Reactor 1 pH, AE-12 | erratic | -0.164 pH | PH wanders with the feed acidity. |
| `AIT-10` | AMD feed conductivity | flat | +0 uS/cm | No change in the water (rules out acid slug from the pit). |

## Operator actions (not faults)

### BEN-001: operator raised the reactor pH setpoint on purpose

2024-04-07 05:22 to 2024-04-08 00:01 UTC. `AIC-12.SP` was raised from 10.0 to 10.4 after a pond sample came back close to the zinc limit, and later returned. The slurry flow and lime dose rise and both pH probes follow the setpoint, as the chemistry says they should. Nothing is abnormal: the setpoint tag shows the change.

### BEN-002: operator raised the treatment rate on purpose

2024-04-28 22:39 to 2024-04-30 15:28 UTC. `FIC-1.SP` was raised from 625 to 690 m3/h to draw the pit down faster and later returned. The pit pumps speed up and draw more power, and the lime slurry flow rises in proportion. A method that flags this as a fault is reacting to an intended change: the setpoint tag shows it.

## Machine-readable files

The `metadata/` folder holds the same information for code:

- `labels_60s.parquet`: one row per minute, with the event ID, root cause and whether it is a fault, aligned with `historian_60s.parquet`. Use it to train or score a fault detection model.
- `ground_truth.json`: everything in this file, including the evidence for every event.
- `manifest.json`: the full configuration and random seed. Running HistorianSim with it reproduces the dataset exactly.

Generated by HistorianSim 0.1.0, seed 7.
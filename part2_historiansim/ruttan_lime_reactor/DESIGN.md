# RX-1: Ruttan Mine WTP lime neutralisation reactor, plant design

Design document for `plants/ruttan_lime_reactor`. Written and approved before
any code.

**Basis.** The unit is Reactor 1 of the Ruttan Mine Site water treatment plant
(Manitoba), as drawn on the KGS Group as-built P&IDs M701 / M702 rev 0
(2023-10-26) and described in the KGS summary report of 2024-11-01. The
equipment, line sizes, volumes and operating facts (pH target about 10,
about 30,000 m3/d across two reactor trains, 0.9 kg CaO per m3 treated,
late-May to mid-October season) come from those documents.

**Assumptions beyond the drawings** (needed for a closed-loop dataset):

- The as-built shows hand switches only. Here, as in many lime plants and in
  the 2014 C-770 draft design (speed controllers SC-5..SC-8 on the slurry
  pumps), the reactor pH is controlled by trimming the lime slurry flow,
  which is controlled by the injection pump VFD speed.
- Instruments added that are not on M701/M702: lime slurry magmeter
  FIT-11 and discharge pressure PIT-11 on 4"-LS-011, slurry density DIT-1 on
  the Storage 1 outlet, a second pH probe AIT-13 in Reactor 1, feed
  conductivity AIT-10 and header pressure PIT-10 on 10"-CTW-003, reactor
  level LIT-12, open pit level LIT-PIT, and motor power readbacks from the
  VFDs (JI-15, JI-S1) and agitator AG-1 (JI-A1).
- Tags printed on the drawings keep their numbers: FIT-1 / FE-1, AE-12,
  LT-1, SC-15, HS-S1. Reactor 1 has no printed tag; it is called RX-1.

## 1. Service

RX-1 neutralises acid mine drainage (AMD) pumped from the flooded Ruttan
open pit with hydrated lime slurry. Raising the pH to about 10 converts the
dissolved metals to hydroxides, which leave with the overflow as a
low-density sludge and settle in the downstream settling ponds.

```
2 H+        + Ca(OH)2 -> Ca2+ + 2 H2O              free acidity
2 Fe3+      + 3 Ca(OH)2 -> 2 Fe(OH)3 + 3 Ca2+      precipitates from pH ~3
2 Al3+      + 3 Ca(OH)2 -> 2 Al(OH)3 + 3 Ca2+      from pH ~5
Me2+ (Fe2+, Zn, Cu) + Ca(OH)2 -> Me(OH)2 + Ca2+    from pH ~7.5-8.5
Mn2+, Mg2+  + Ca(OH)2 -> Me(OH)2 + Ca2+            from pH ~9-10.5
```

Product specification: reactor pH 10.0 +/- 0.3 (compliance at the
downstream ponds needs Zn and Cu fully precipitated, which happens above pH
about 9.3; above 10.5 lime is wasted and Mg precipitation adds sludge).

## 2. Equipment and flow

```
 RUTTAN OPEN PIT (LIT-PIT)                         SLAKER S-1 (lime + raw water)
   PU-15 / PU-2 submersible pumps, VFD SC-15            | slaker transfer pump, VFD
   JI-15 motor power                                    |  LIC-1 -> SC-STP (SI-STP)
   | 14"-CTW-003 upper header, 2 x 8" risers            v
   |                                             +--------------+
   | PIT-10  AIT-10 (conductivity)  TI-10        |  STORAGE 1   |  LT-1 (LIT-1)
   | FE-1 / FIT-1   FIC-1 -> SC-15               |  AG-1 (JI-A1)|  DIT-1 density (outlet)
   v 10"-CTW-003                                 +------+-------+
 +--------------------------------------+               | 4"-LS-009
 |  RX-1 REACTOR 1, 20,000 USgal        |<--------------+ INJECTION PUMP 1 (PC), VFD SC-S1
 |  agitators R1-1..R1-4                |  4"-LS-011    SI-S1 speed, JI-S1 power
 |  AE-12 / AIT-12 pH (+ temperature)   |  FIT-11, PIT-11
 |  AIT-13 second pH probe              |  FIC-11 (slave) <- AIC-12 (master, pH)
 |  LIT-12 level, overflow weir         |
 +------------------+-------------------+
                    | 14"-TW-001 gravity overflow
                    v
              MILL POND / settling ponds
```

## 3. Design point (checked by calculation, `design_calc.py` in the build notes)

| Quantity | Value |
|---|---|
| AMD feed | 625 m3/h (15,000 m3/d, half the 30,000 m3/d plant) at 14 degC |
| Feed chemistry | pH 2.8; acidity to pH 10 of 27.3 meq/L (free acid 1, Fe(III) 6, Al 4.5, Fe(II)/Zn/Cu 12, Mn 2, Mg 6 meq/L) |
| Feed conductivity | about 3,000 uS/cm |
| Reactor working volume | 69 m3 (30 m2 x 2.31 m; overflow weir crest 2.10 m) |
| Residence time | 6.6 min |
| Lime slurry | 15 wt % Ca(OH)2, 1,091 kg/m3, 4,415 eq/m3 |
| Lime dissolved in the reactor | 90 % (first-order dissolution, time constant 45 s) |
| Slurry flow | 4.3 m3/h; dose 0.85 kg CaO/m3 (report: about 0.9) |
| Injection pump | progressive cavity, 11.4 m3/h at full speed, 3 % slip, speed 39 % |
| Storage 1 | 16.6 m2, level 3.4 m (57 m3), 13 h of slurry |
| Pit pumps (pair) | 45 m total head at design (38 m static from pit EL 265 m, 7 m friction), speed about 70 %, 106 kW |
| pH sensitivity | +/- 2 % lime gives +/- 0.1 pH; buffered by Mn and Mg near 10 |

Every manipulated speed sits between 35 % and 75 % at design. Every
transmitter range puts its normal reading at 20-60 % of span.

## 4. States and physics

Six states: reactor level `h`, reactor acidity strength `s` (feed acidity
carried into the reactor, as a fraction of design), dissolved base `Z`
(eq/m3), undissolved lime `L` (eq/m3), Storage 1 level `hs`, Storage 1
slurry solids `ws` (wt fraction).

```
A dh/dt   = Qf + Qs - Qout                 Qout = Cw Lw (h - h_weir)^1.5
V ds/dt   = Qf (s_feed - s) - Qs s
V dZ/dt   = kd(T) L V - (Qf + Qs) Z
V dL/dt   = Qs c_eq(ws) - kd L V - (Qf + Qs) L
As dhs/dt = Qstp - Qs
As hs dws/dt = Qstp (w_slaker - ws)

pH: solve  Z = s * D(pH) + [OH-] - [H+]     D = sum_i eq_i / (1 + 10^(-k_i (pH - pK_i)))
    pKw from temperature (Harned), so warm feed reads lower pH at the same base
Qs  = D_pc N_inj (1 - slip)                slip = slip0 * wear * (dP / dP0)
dP  = dP_static + K_ls Qs^2                (scaling in 4"-LS-011 raises K_ls)
Qf  : pump pair H = H0 N^2 head_factor - b Q^2 = (z_wtp - z_pit) + K_f Q^2
JI-15 = rho g Qf H / eta(Q, wear);  JI-S1 = dP D N / eta + friction(N, wear)
kd  = kd0 * lime_reactivity * (1.03)^(T - 14)
```

Measurement layer: pH probes have a 20 s response; density, flows and
pressures use the engine's instrument classes.

## 5. Control

| Loop | Measures | Moves | Notes |
|---|---|---|---|
| FIC-1 | AMD feed flow FIT-1 | SC-15 pit pump speed | sets throughput |
| AIC-12 | reactor pH AIT-12 | FIC-11 setpoint | master; slow and deliberately loose (pH is nonlinear) |
| FIC-11 | lime slurry flow FIT-11 | SC-S1 injection pump speed | cascade slave |
| LIC-1 | Storage 1 level LIT-1 | SC-STP slaker transfer pump speed | loose averaging level control |

## 6. Disturbances (sharing the weather)

- AMD feed temperature follows ambient (pit surface water), daily and seasonal.
- Feed acidity strength wanders +/- 3 % over hours to days (pit stratification, inflow from Ruttan Lake).
- Slaker product solids wander +/- 0.4 wt % (batch to batch).
- Lime reactivity wanders +/- 2 % (truck to truck).
- Open pit level: slow wander about EL 265 m.
- Neighbouring equipment tags (Reactor 2 train and others) share only the weather.

## 7. Fault catalog: 20 causes in 5 classes

### S1: lime demand rising, pH on setpoint (slow)

| ID | Cause | Layer | Component | What separates it |
|---|---|---|---|---|
| RC-A1 | Feed acidity increase (more acidic pit water) | disturbance | open pit water | AIT-10 conductivity rises; DIT-1 flat; AIT-13 agrees with AIT-12 |
| RC-A2 | Weak slurry from the slaker | upstream | slaker S-1 | DIT-1 falls slowly (13 h tank lag); AIT-10 flat; CALC-DOSE (kg CaO/m3) flat while slurry flow rises |
| RC-A3 | pH probe AE-12 drifting low (lime coating) | instrument | AE-12 | AIT-13 rises away from AIT-12; true dose rises; AIT-10, DIT-1 flat |
| RC-A4 | Hard-burned lime, slow dissolution | process | quicklime supply | CALC-DOSE rises with AIT-10, DIT-1 flat and both probes agreeing |

### S2: lime slurry flow per unit pump speed falling (slow)

| ID | Cause | Layer | Component | What separates it |
|---|---|---|---|---|
| RC-B1 | Injection Pump 1 stator wear (slip) | process | Injection Pump 1 | SI-S1 rises at constant FIT-11; PIT-11 flat; JI-S1 slightly falls |
| RC-B2 | Lime scale building in 4"-LS-011 | process | injection line | PIT-11 rises; JI-S1 rises |
| RC-B3 | Slurry magmeter FIT-11 reading low | instrument | FIT-11 | SI-S1 flat; CALC-DOSE falls; pH and AIT-13 flat |

### S3: pit pumps working harder, feed flow on setpoint (slow)

| ID | Cause | Layer | Component | What separates it |
|---|---|---|---|---|
| RC-C1 | Pit drawdown (static head rises) | disturbance | open pit level | LIT-PIT falls; PIT-10 flat |
| RC-C2 | Pit pump impeller wear | process | PU-15 / PU-2 | power per unit flow rises; LIT-PIT and PIT-10 flat |
| RC-C3 | Scale building in the 10"-CTW-003 feed line | process | feed line / FE-1 run | PIT-10 rises; LIT-12 and lime demand flat |
| RC-C4 | Feed magmeter FIT-1 reading low | instrument | FIT-1 | real flow rises: LIT-12 rises, PIT-10 rises, lime slurry flow rises |

### S4: reactor pH off target (acute)

| ID | Cause | Layer | Component | What separates it |
|---|---|---|---|---|
| RC-D1 | AIC-12 left in manual | control | AIC-12 | AIC-12.MODE = 0; FIC-11.SP frozen |
| RC-D2 | Injection pump trip | process | Injection Pump 1 drive | SI-S1 and FIT-11 to zero; LIT-1 rises |
| RC-D3 | Slaker transfer pump failure | process | slaker transfer pump | LIT-1 falls over hours with LIC-1 output at 100 %, then slurry flow collapses |
| RC-D4 | pH probe AE-12 frozen | instrument | AE-12 | AIT-12 flat-lines while AIT-13 moves |
| RC-D5 | Acid slug from the pit | disturbance | open pit water | AIT-10 steps up; injection pump runs to full speed |

### S5: reactor pH cycling (cycling)

| ID | Cause | Layer | Component | What separates it |
|---|---|---|---|---|
| RC-E1 | Pit pump vortexing / air entrainment | disturbance | PU-15 / PU-2 suction | FIT-1 and JI-15 cycle first; SC-15 hunts |
| RC-E2 | Storage 1 agitator AG-1 degraded (slurry stratifies) | process | AG-1 | JI-A1 falls; DIT-1 cycles; FIT-11 steady |
| RC-E3 | Feed acidity pulsing | disturbance | open pit inflow | AIT-10 cycles first; FIT-1, DIT-1 steady |
| RC-E4 | Injection pump suction partly blocked (intermittent) | process | Injection Pump 1 suction | FIT-11 and SI-S1 cycle; DIT-1 and JI-A1 steady |

## 8. The benchmark scenario: `ruttan-rca` (recipe `rca-benchmark`)

| # | Cause | Class | Layer | Severity |
|---|---|---|---|---|
| 1 | RC-B1 Injection Pump 1 stator wear | S2 | process | moderate |
| 2 | RC-A2 weak slurry from the slaker | S1 | upstream | moderate |
| 3 | RC-E1 pit pump vortexing | S5 | disturbance | moderate |
| 4 | RC-C3 feed line scaling | S3 | process | moderate |
| 5 | RC-A3 pH probe AE-12 drifting low | S1 | instrument | subtle |
| 6 | RC-D3 slaker transfer pump failure | S4 | process | obvious |
| 7 | RC-E2 Storage 1 agitator degraded | S5 | process | moderate |
| 8 | RC-C4 feed magmeter FIT-1 reading low | S3 | instrument | subtle |
| 9 | RC-D1 AIC-12 left in manual | S4 | control | obvious |

Nine distinct components, five classes, four layers. Each pinned cause has at
least two unpinned competitors in its class.

Benign events:
- pH setpoint raised 10.0 to 10.4 for a day (compliance caution after a pond sample); lime demand rises like S1, but AIC-12.SP moved;
- throughput increase, FIC-1 setpoint 625 to 690 m3/h (higher pit inflow); pit pump speed rises like S3, but FIC-1.SP moved.

## 9. Acceptance

`historiansim check-plant ruttan_lime_reactor` stages 1-5, the full battery on the 90-day
run, and a blind diagnosis.

"""The RX-1 sections of the process description.

Every figure is computed from :class:`RuttanLimeReactor` and the loop and
disturbance configuration, so the document cannot drift from the model. It
describes the plant and how to read its data; it never lists failure modes.
"""

from __future__ import annotations

from historiansim.config.schema import ScenarioConfig
from historiansim.plants.base import PlantDescription, Section
from historiansim.plants.ruttan_lime_reactor.loops import (
    DESIGN_D,
    DESIGN_TARGETS,
    SLURRY_SP_RANGE,
    design_point,
    plant_channels,
)
from historiansim.plants.ruttan_lime_reactor.model import (
    CAO_PER_CAOH2,
    SPECIES,
    base_demand,
    ph_from_charge,
    slurry_density,
)

__all__ = ["describe"]

TAG_NOTES = {
    "FIC-1.PV": "AMD feed flow to Reactor 1, magnetic flowmeter FE-1 / FIT-1 on 10\"-CTW-003 at the plant. Controlled variable of FIC-1.",
    "FIC-1.SP": "Operator-entered feed rate: this sets the treatment rate of the train.",
    "FIC-1.OP": "Speed demand to the pit pump VFD SC-15.",
    "FIC-1.MODE": "Controller mode (0 MAN, 1 AUTO, 2 CAS). Normal: 1.",
    "AIC-12.PV": "Reactor 1 pH from probe AE-12, temperature compensated. Controlled variable of AIC-12.",
    "AIC-12.SP": "Operator-entered pH setpoint.",
    "AIC-12.OP": "Master output, 0-100 %, written to FIC-11 as its setpoint (section 5).",
    "AIC-12.MODE": "Controller mode. Normal: 1.",
    "FIC-11.PV": "Lime slurry flow, magnetic flowmeter FIT-11 on 4\"-LS-011.",
    "FIC-11.SP": "Remote setpoint from AIC-12 when in cascade.",
    "FIC-11.OP": "Speed demand to the Injection Pump 1 VFD SC-S1.",
    "FIC-11.MODE": "Controller mode. Normal: 2 (CAS).",
    "LIC-1.PV": "Storage 1 level, LT-1.",
    "LIC-1.SP": "Operator-entered Storage 1 level setpoint.",
    "LIC-1.OP": "Speed demand to the slaker transfer pump VFD.",
    "LIC-1.MODE": "Controller mode. Normal: 1.",
    "SI-15": "Speed feedback from the pit pump VFD (both duty pumps run at the same speed).",
    "SI-S1": "Speed feedback from the Injection Pump 1 VFD.",
    "SI-STP": "Speed feedback from the slaker transfer pump VFD.",
    "PIT-10": "Pressure on the 10\"-CTW-003 header at the pit rim, downstream of the riser check valves.",
    "AIT-10": "Conductivity of the AMD feed at the plant inlet, referenced to 25 degC.",
    "TI-10": "AMD feed temperature at the plant inlet.",
    "LIT-PIT": "Open pit water surface elevation, geodetic metres.",
    "JI-15": "Total motor power of the running pit pumps, from the VFD.",
    "AIT-13": "Reactor 1 pH, second probe in its own holder on the opposite side of the tank. Indication only.",
    "TI-12": "Reactor 1 temperature from the element in the AE-12 probe body.",
    "LIT-12": "Reactor 1 level. The tank overflows a weir to 14\"-TW-001, so the level is the weir crest plus the head of water over it.",
    "PIT-11": "Injection Pump 1 discharge pressure on 4\"-LS-011.",
    "DIT-1": "Lime slurry density on the Storage 1 outlet line 4\"-LS-009, upstream of the injection pump.",
    "JI-S1": "Injection Pump 1 motor power, from the VFD.",
    "JI-A1": "Storage 1 agitator AG-1 motor power.",
    "TI-901": "Ambient air temperature at the water treatment plant.",
}


def describe(cfg: ScenarioConfig) -> PlantDescription:
    unit, u, x, sig = design_point()
    p = unit.params
    d = dict(DESIGN_D)
    ch = plant_channels()
    h, s, z, lime, hs, ws = (float(v) for v in x)
    qf = DESIGN_TARGETS["FT-1"]
    qs = sig["FT-11"]
    vol = p["area"] * h
    tau_min = vol / (qf + qs) * 60.0
    kd = unit.kd(d, p)
    frac = kd * tau_min * 60.0 / (1.0 + kd * tau_min * 60.0)
    rho = slurry_density(d["w_slaker"])
    dose = qs * rho * d["w_slaker"] * CAO_PER_CAOH2 / qf
    feed_ph = ph_from_charge(0.0, 1.0, d["T_feed"])
    total_acidity = base_demand(10.0, 1.0, d["T_feed"])
    ph_lo = ph_from_charge(0.98 * z, s, d["T_feed"])
    ph_hi = ph_from_charge(1.02 * z, s, d["T_feed"])
    head = unit.pump_head(qf / 3600.0, p, d)
    stor_h = hs * p["area_s"] / qs

    s1: list[str] = []
    w = s1.append
    w("Reactor 1 (RX-1) is the first of two parallel neutralisation trains at the")
    w("Ruttan Mine Site water treatment plant in northern Manitoba. It treats acid")
    w("mine drainage (AMD) pumped from the flooded Ruttan open pit with hydrated")
    w("lime slurry. Raising the pH to about 10 converts the dissolved iron,")
    w("aluminium, zinc, copper and manganese to hydroxides, which leave with the")
    w("overflow and settle in the downstream ponds before discharge.")
    w("")
    w(f"Target: reactor pH {DESIGN_TARGETS['AT-12']:.1f}, held within about +/-0.3. Below")
    w("about 9.3 zinc and copper are not fully precipitated; above about 10.5 lime is")
    w("wasted and magnesium precipitation adds sludge. The plant runs seasonally,")
    w("late May to mid-October.")

    s2: list[str] = []
    w = s2.append
    w("**Feed.** Two submersible pumps in the pit (PU-15 and PU-2 on the upper")
    w("header, on a common VFD SC-15) lift the water through risers to the")
    w("10\"-CTW-003 line and on to the plant. FIC-1 sets the feed rate with FIT-1.")
    w("")
    w(f"**Reactor RX-1.** An agitated open tank of {p['area']:.0f} m2 (20,000 USgal) with")
    w(f"four agitators. It overflows a weir at {p['h_weir']:.2f} m to the 14\"-TW-001 gravity line.")
    w("Lime slurry enters below the surface near the feed inlet.")
    w("")
    w("**Lime system.** Quicklime from the silo is slaked in slaker S-1 and pumped")
    w("by the slaker transfer pump to Storage 1, an agitated tank (AG-1) of")
    w(f"{p['area_s']:.1f} m2. Injection Pump 1, a progressive cavity pump on VFD SC-S1,")
    w("draws slurry from Storage 1 through 4\"-LS-009 and delivers it through")
    w("4\"-LS-011 to the reactor.")

    s3: list[str] = []
    w = s3.append
    w("| Quantity | Design value |")
    w("|---|---|")
    w(f"| AMD feed | {qf:.0f} m3/h at {d['T_feed']:.0f} degC |")
    w(f"| Feed pH | {feed_ph:.1f} |")
    w(f"| Feed acidity to pH 10 | {total_acidity:.1f} meq/L |")
    w(f"| Feed conductivity | {p['cond0']:.0f} uS/cm |")
    w(f"| Reactor level / volume | {h:.2f} m / {vol:.0f} m3 |")
    w(f"| Residence time | {tau_min:.1f} min |")
    w(f"| Lime slurry | {100 * d['w_slaker']:.0f} wt % Ca(OH)2, {rho:.0f} kg/m3 |")
    w(f"| Slurry flow | {qs:.2f} m3/h |")
    w(f"| Lime dose | {dose:.2f} kg CaO per m3 treated |")
    w(f"| Lime dissolved in the reactor | about {100 * frac:.0f} % |")
    w(f"| Storage 1 level / hold-up | {hs:.1f} m / about {stor_h:.0f} h of slurry |")
    w(f"| Pit pump total head | {head:.0f} m ({p['z_wtp'] - d['z_pit']:.0f} m static) |")
    w(f"| Pit pump speed / power | {100 * u['SC-15']:.0f} % / {sig['JT-15']:.0f} kW |")
    w(f"| Injection pump speed | {100 * u['SC-S1']:.0f} % |")

    s4: list[str] = []
    w = s4.append
    w("**Neutralisation chemistry.** The feed's acidity is a stack of buffers that")
    w("lime consumes one after another as the pH rises:")
    w("")
    w("| Component | meq/L | Consumed around pH |")
    w("|---|---|---|")
    for name, eq, pk, _ in SPECIES:
        w(f"| {name} | {eq:g} | {'below 3' if pk is None else f'{pk:g}'} |")
    w("")
    w("The titration curve is steep where no buffer acts and flat inside a buffer.")
    w("At the operating point the Mn and Mg buffers keep it moderate: 2 % less")
    w(f"dissolved lime gives pH {ph_lo:.2f}, 2 % more gives pH {ph_hi:.2f}. Further")
    w("below target the curve becomes much steeper, so a lime shortfall that")
    w("crosses pH 9 makes the pH fall quickly.")
    w("")
    w("**Lime dissolution.** Hydrated lime dissolves with a time constant of about")
    w(f"{1 / p['kd0']:.0f} s at {d['T_feed']:.0f} degC, faster in warmer water. With a residence time of")
    w(f"{tau_min:.1f} min, about {100 * (1 - frac):.0f} % of the lime fed leaves undissolved in the overflow.")
    w("The lime need per cubic metre therefore depends on how quickly the lime")
    w("dissolves as well as on the water.")
    w("")
    w("**Reactor level.** Flow over the weir goes as the head over the crest to the")
    w("power 1.5, so the level moves only a few centimetres with throughput.")
    w("")
    w("**Pit pumps.** The pump pair delivers head `H0 N^2 - b Q^2` at speed fraction")
    w("`N`; the system needs the static lift from the pit surface to the plant plus")
    w("line friction going as Q^2. At fixed flow the speed rises when the pit level")
    w("falls. The header pressure `PIT-10` sits at the pit rim, so it reflects the")
    w("friction of the line from the rim to the plant and the small remaining lift,")
    w("not the pit level.")
    w("")
    w("**Injection pump.** A progressive cavity pump delivers its displacement times")
    w("speed, less a slip that grows with discharge pressure. Flow per percent of")
    w("speed is therefore nearly constant. Discharge pressure is the lift into the")
    w("reactor plus friction in 4\"-LS-011.")
    w("")
    w(f"**Storage 1.** About {stor_h:.0f} h of hold-up. A change in the slaker's product reaches")
    w("the injection pump smoothed and delayed by the tank.")

    s5: list[str] = []
    w = s5.append
    w("| Loop | Measures | Moves | Notes |")
    w("|---|---|---|---|")
    w("| FIC-1 | feed flow FIT-1 | pit pump VFD SC-15 | sets throughput |")
    w("| AIC-12 | reactor pH AE-12 | FIC-11 setpoint | master, deliberately slow |")
    w("| FIC-11 | slurry flow FIT-11 | Injection Pump 1 VFD SC-S1 | cascade slave |")
    w("| LIC-1 | Storage 1 level LT-1 | slaker transfer pump VFD | averaging level control |")
    w("")
    w("AIC-12 writes 0-100 % of output as a slurry flow setpoint of")
    w(f"{SLURRY_SP_RANGE[0]:g}-{SLURRY_SP_RANGE[1]:g} m3/h. It is tuned slowly because the titration curve")
    w("steepens sharply below the operating point. Because it holds the pH, a")
    w("change in how much lime the water needs, or in how much base each cubic")
    w("metre of slurry carries, shows up in the slurry flow and its setpoint, not")
    w("in the pH. LIC-1 is loose: Storage 1 is a surge tank and its level is allowed")
    w("to move.")

    s9: list[str] = []
    w = s9.append
    tf, sf = ch["T_feed"], ch["s_feed"]
    w("**Ambient temperature** (`TI-901`). Follows the season, a daily cycle and")
    w("multi-day weather swings.")
    w("")
    w(f"**Feed water.** The pit surface water is at about {tf.mean:.0f} degC and follows the")
    w(f"weather heavily damped, roughly {tf.ambient_coupling:.2f} degC per degC of ambient departure.")
    w(f"Its acidity varies by about +/-{100 * sf.sigma:.1f} % over hours to days with")
    w("stratification in the pit and inflow; the conductivity follows it.")
    w("")
    w(f"**Lime.** The slaker's product varies by about +/-{ch['w_slaker'].sigma:.1f} wt % from")
    w("batch to batch, and quicklime reactivity varies slightly from truck to truck.")
    w("")
    w(f"**Pit level.** Wanders slowly by a few tenths of a metre about EL {ch['z_pit'].mean:.0f} m.")
    w("")
    w("Warmer water dissolves lime faster, so the lime dose has a slight seasonal")
    w("and daily pattern with no change in the water chemistry.")

    calc_notes = [
        "- `CALC-DOSE` converts the measured slurry flow to kg CaO per m3 of water,",
        "  using the slurry density `DIT-1` to infer its solids content. It inherits",
        "  the errors of three meters.",
        "- `CALC-PUMPEFF` compares the measured slurry flow with the pump's",
        "  displacement at the measured speed. A healthy pump at design pressure",
        f"  reads about {sig['FT-11'] / (11.4 * u['SC-S1']) * 100:.0f} %.",
    ]

    return PlantDescription(
        title="RX-1 Ruttan Lime Neutralisation Reactor: Process Description",
        intro=[],
        sections=[
            Section("Service and product requirements", s1),
            Section("Equipment and process flow", s2),
            Section("Design basis", s3),
            Section("Process physics", s4),
            Section("Control strategy", s5),
            "tags",
            "calcs",
            "instruments",
            Section("Utilities and external influences", s9),
            "neighbours",
            "files",
        ],
        tag_notes=TAG_NOTES,
        calc_definitions=[
            ("CALC-DOSE", "kg/m3", "Lime dose: `FIC-11.PV x DIT-1 x w x 0.757 / FIC-1.PV`, "
                                   "`w = (1 - 1000 / DIT-1) / (1 - 1000 / 2240)`"),
            ("CALC-PUMPEFF", "%", "Injection pump volumetric efficiency: "
                                  "`100 x FIC-11.PV / (11.4 x SI-S1 / 100)`"),
        ],
        calc_notes=calc_notes,
        instrument_notes=[
            "- **pH probes** `AIC-12.PV` and `AIT-13` respond in about 20 s and drift",
            "  slowly between calibrations, so the two normally differ by a few hundredths.",
            "- **Motor powers** come from the drives and carry load ripple.",
        ],
        timezone_label="US Central",
        diurnal_sources="ambient and the feed water temperature",
    )

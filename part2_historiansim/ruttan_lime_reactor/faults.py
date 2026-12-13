"""The fault catalog for RX-1, organised by symptom.

Five symptom classes, twenty root causes, four injection layers:

======  ==========================================================  ======
Class   First observable                                            Causes
======  ==========================================================  ======
S1      lime slurry demand rising, reactor pH on setpoint           4
S2      lime slurry flow per unit pump speed falling                3
S3      pit pumps working harder, feed flow on setpoint             4
S4      reactor pH off target                                       5
S5      cycling on the feed or lime side                            4
======  ==========================================================  ======

The pH cascade is what makes S1 hard. AIC-12 absorbs every change in how much
lime the water needs, or how much base each cubic metre of slurry delivers,
by moving the slurry flow setpoint. pH stays on target and the information
lives in the slurry flow, the slurry density, the feed conductivity and the
second pH probe.
"""

from __future__ import annotations

from historiansim.faults.base import (
    ControlFault,
    DisturbanceFault,
    Erratic,
    Exponential,
    InstrumentFault,
    Linear,
    ProcessFault,
    Step,
)
from historiansim.faults.catalog import Evidence, FaultCatalog, RootCause, SymptomClass

__all__ = ["CATALOG", "SYMPTOMS"]

DAY = 86400.0
HOUR = 3600.0

SYMPTOMS = {
    "S1": SymptomClass(
        id="S1",
        label="lime slurry demand rising, reactor pH on setpoint",
        first_observable="FIC-11.SP",
        description=(
            "Reactor pH holds its setpoint, but the pH controller is asking for "
            "more lime slurry every day. Either the water needs more base, or "
            "each cubic metre of slurry delivers less, or the pH reading the "
            "controller sees has changed. The feed conductivity, the slurry "
            "density and the second pH probe decide which."
        ),
    ),
    "S2": SymptomClass(
        id="S2",
        label="lime slurry flow per unit pump speed falling",
        first_observable="CALC-PUMPEFF",
        description=(
            "The injection pump delivers less measured slurry for each percent "
            "of speed. The pump, the line it pushes into, or the flowmeter that "
            "measures it has changed."
        ),
    ),
    "S3": SymptomClass(
        id="S3",
        label="pit pumps working harder, feed flow on setpoint",
        first_observable="SI-15",
        description=(
            "Feed flow holds its setpoint, but the pit pump VFD runs faster and "
            "draws more power to deliver it. Either the lift has grown, the "
            "pumps have lost head, the line has more resistance, or more water "
            "is really flowing than the meter says."
        ),
    ),
    "S4": SymptomClass(
        id="S4",
        label="reactor pH off target",
        first_observable="AIC-12.PV",
        tempo="acute",
        description=(
            "Reactor pH has left its setpoint, or the two pH probes disagree "
            "suddenly. Lime has stopped arriving, the control system has "
            "stopped acting, the water has changed abruptly, or a probe is "
            "wrong."
        ),
    ),
    "S5": SymptomClass(
        id="S5",
        label="cycling on the feed or lime side",
        first_observable="AIC-12.PV",
        tempo="cycling",
        description=(
            "Something on the feed or lime side has started to cycle with a "
            "period of tens of minutes to hours. The question is where the "
            "oscillation enters: the pit pumps, the water, Storage 1 or the "
            "injection pump."
        ),
    ),
}


# ---------------------------------------------------------------------------
# builders
# ---------------------------------------------------------------------------

def _acidity_up(onset, severity):
    mag = {"subtle": 0.08, "moderate": 0.15, "obvious": 0.25}[severity]
    return DisturbanceFault(
        id="RC-A1", channel="s_feed", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=3 * DAY), mode="offset", label="feed acidity increase",
    )


def _weak_slurry(onset, severity):
    mag = {"subtle": -0.015, "moderate": -0.025, "obvious": -0.04}[severity]
    return DisturbanceFault(
        id="RC-A2", channel="w_slaker", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=1 * DAY), mode="offset", label="weak slurry from the slaker",
    )


def _probe_drift(onset, severity):
    mag = {"subtle": -0.20, "moderate": -0.35, "obvious": -0.50}[severity]
    return InstrumentFault(
        id="RC-A3", tag="AIC-12.PV", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=5 * DAY), mode="offset", label="pH probe AE-12 drifting low",
    )


def _hard_burned(onset, severity):
    mag = {"subtle": 0.25, "moderate": 0.40, "obvious": 0.55}[severity]
    return ProcessFault(
        id="RC-A4", param="lime_factor", magnitude=mag, onset_s=onset,
        profile=Exponential(tau_s=2 * DAY), mode="scale", label="hard-burned lime",
    )


def _stator_wear(onset, severity):
    mag = {"subtle": 2.0, "moderate": 4.0, "obvious": 7.0}[severity]
    return ProcessFault(
        id="RC-B1", param="stator_wear", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=6 * DAY), mode="offset", label="Injection Pump 1 stator wear",
    )


def _ls_scale(onset, severity):
    mag = {"subtle": 1.5, "moderate": 3.0, "obvious": 5.0}[severity]
    return ProcessFault(
        id="RC-B2", param="ls_scale", magnitude=mag, onset_s=onset,
        profile=Exponential(tau_s=4 * DAY), mode="offset", label="lime scale in 4\"-LS-011",
    )


def _slurry_meter_low(onset, severity):
    mag = {"subtle": -0.4, "moderate": -0.7, "obvious": -1.0}[severity]
    return InstrumentFault(
        id="RC-B3", tag="FIC-11.PV", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=5 * DAY), mode="offset",
        label="lime slurry magmeter FIT-11 reading low",
    )


def _drawdown(onset, severity):
    mag = {"subtle": -2.0, "moderate": -3.5, "obvious": -5.0}[severity]
    return DisturbanceFault(
        id="RC-C1", channel="z_pit", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=4 * DAY), mode="offset", label="open pit drawdown",
    )


def _impeller_wear(onset, severity):
    mag = {"subtle": 0.04, "moderate": 0.07, "obvious": 0.10}[severity]
    return ProcessFault(
        id="RC-C2", param="impeller_wear", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=6 * DAY), mode="offset", label="pit pump impeller wear",
    )


def _line_scale(onset, severity):
    mag = {"subtle": 0.3, "moderate": 0.6, "obvious": 1.0}[severity]
    return ProcessFault(
        id="RC-C3", param="line_scale", magnitude=mag, onset_s=onset,
        profile=Exponential(tau_s=4 * DAY), mode="offset",
        label="scale building in the 10\"-CTW-003 feed line",
    )


def _feed_meter_low(onset, severity):
    mag = {"subtle": -40.0, "moderate": -70.0, "obvious": -110.0}[severity]
    return InstrumentFault(
        id="RC-C4", tag="FIC-1.PV", magnitude=mag, onset_s=onset,
        profile=Linear(ramp_s=5 * DAY), mode="offset",
        label="feed magmeter FIT-1 reading low",
    )


def _ph_manual(onset, severity):
    hours = {"subtle": 6.0, "moderate": 12.0, "obvious": 20.0}[severity]
    return ControlFault(
        id="RC-D1", loop="AIC-12", action="manual", onset_s=onset,
        end_s=onset + hours * HOUR, value=0.0, label="AIC-12 left in manual",
    )


def _injection_trip(onset, severity):
    return ProcessFault(
        id="RC-D2", param="inj_avail", magnitude=1.0, onset_s=onset,
        profile=Step(), mode="scale", label="Injection Pump 1 drive trip",
    )


def _stp_failure(onset, severity):
    mag = {"subtle": 0.6, "moderate": 0.85, "obvious": 1.0}[severity]
    return ProcessFault(
        id="RC-D3", param="stp_factor", magnitude=mag, onset_s=onset,
        profile=Step(), mode="scale", label="slaker transfer pump failure",
    )


def _probe_offset(onset, severity):
    mag = {"subtle": 0.3, "moderate": 0.5, "obvious": 0.8}[severity]
    return InstrumentFault(
        id="RC-D4", tag="AIC-12.PV", magnitude=mag, onset_s=onset,
        profile=Step(), mode="offset", label="pH probe AE-12 reference poisoned, reading high",
    )


def _acid_slug(onset, severity):
    mag = {"subtle": 0.3, "moderate": 0.5, "obvious": 0.8}[severity]
    return DisturbanceFault(
        id="RC-D5", channel="s_feed", magnitude=mag, onset_s=onset,
        profile=Step(), mode="offset", label="acid slug from the pit",
    )


def _vortexing(onset, severity):
    mag = {"subtle": -0.04, "moderate": -0.07, "obvious": -0.10}[severity]
    return DisturbanceFault(
        id="RC-E1", channel="pit_suction", magnitude=mag, onset_s=onset,
        profile=Erratic(tau_s=HOUR, period_s=1200.0, depth=0.9), mode="scale",
        label="pit pump vortexing",
    )


def _agitator(onset, severity):
    mag = {"subtle": 0.25, "moderate": 0.40, "obvious": 0.55}[severity]
    return ProcessFault(
        id="RC-E2", param="ag_loss", magnitude=mag, onset_s=onset,
        profile=Erratic(tau_s=2 * HOUR, period_s=7200.0, depth=0.8), mode="offset",
        label="Storage 1 agitator AG-1 degraded",
    )


def _acidity_pulsing(onset, severity):
    mag = {"subtle": 0.06, "moderate": 0.10, "obvious": 0.15}[severity]
    return DisturbanceFault(
        id="RC-E3", channel="s_feed", magnitude=mag, onset_s=onset,
        profile=Erratic(tau_s=HOUR, period_s=3600.0, depth=0.9), mode="scale",
        label="feed acidity pulsing",
    )


def _suction_block(onset, severity):
    mag = {"subtle": 0.10, "moderate": 0.20, "obvious": 0.30}[severity]
    return ProcessFault(
        id="RC-E4", param="suction_block", magnitude=mag, onset_s=onset,
        profile=Erratic(tau_s=HOUR, period_s=900.0, depth=0.9), mode="offset",
        label="Injection Pump 1 suction partly blocked",
    )


# ---------------------------------------------------------------------------
# the catalog
# ---------------------------------------------------------------------------

CATALOG = FaultCatalog(
    SYMPTOMS,
    [
        # -- S1 ------------------------------------------------------------
        RootCause(
            id="RC-A1", name="acidity_up", label="Feed acidity increase",
            symptom="S1", layer=4, component="open pit water",
            mechanism=(
                "More acidic water reaches the pit pump intakes (stratification in the pit, "
                "or more inflow from the waste rock). Each cubic metre carries more acidity "
                "and dissolved metal, so it needs more lime to reach pH 10."
            ),
            build=_acidity_up, grade="Medium",
            evidence=(
                Evidence("AIT-10", "rises", "feed conductivity rises with the dissolved load",
                         rules_in=("RC-A1",), rules_out=("RC-A2", "RC-A3", "RC-A4")),
                Evidence("CALC-DOSE", "rises", "more CaO per cubic metre of water"),
                Evidence("FIC-11.SP", "rises", "the pH master asks for more slurry"),
                Evidence("DIT-1", "flat", "slurry strength is normal", rules_out=("RC-A2",)),
                Evidence("AIT-13", "flat", "the second probe agrees with the first",
                         rules_out=("RC-A3",)),
            ),
            walkthrough=(
                "Reactor pH holds 10.0 while the slurry flow setpoint `FIC-11.SP` written by "
                "AIC-12 climbs over a few days. The lime dose `CALC-DOSE` rises with it, so "
                "each cubic metre of water is taking more lime. The slurry density `DIT-1` is "
                "normal, which clears a weak slurry, and the second pH probe `AIT-13` tracks "
                "`AIC-12.PV`, which clears a drifting control probe. The feed conductivity "
                "`AIT-10` has risen over the same days: the water itself is carrying more "
                "dissolved acidity."
            ),
            competitors=("weak slurry", "pH probe drift", "hard-burned lime"),
        ),
        RootCause(
            id="RC-A2", name="weak_slurry", label="Weak slurry from the slaker",
            symptom="S1", layer=4, component="slaker S-1",
            mechanism=(
                "The slaker makes thinner slurry (low lime feed from the screw, or too much "
                "slaking water). It reaches the reactor through the 10 h hold-up of Storage 1, "
                "so the slurry density falls slowly and the pH controller makes up the "
                "difference with more volume."
            ),
            build=_weak_slurry, grade="Medium",
            evidence=(
                Evidence("DIT-1", "falls", "the slurry leaving Storage 1 is less dense",
                         rules_in=("RC-A2",), rules_out=("RC-A1", "RC-A3", "RC-A4")),
                Evidence("FIC-11.SP", "rises", "more slurry volume for the same lime"),
                Evidence("CALC-DOSE", "flat", "the CaO delivered per cubic metre is unchanged",
                         rules_out=("RC-A1", "RC-A3", "RC-A4")),
                Evidence("AIT-10", "flat", "the water is unchanged", rules_out=("RC-A1",)),
                Evidence("AIT-13", "flat", "both probes agree", rules_out=("RC-A3",)),
            ),
            walkthrough=(
                "pH holds, and the slurry flow `FIC-11.PV` and its setpoint climb by 15 % or so "
                "over a day or two. The density `DIT-1` at the Storage 1 outlet falls over the "
                "same period, slowly, because the tank holds about ten hours of slurry. Once "
                "the density is used, the dose `CALC-DOSE` is unchanged: the reactor is "
                "receiving the same lime, carried in more water. Feed conductivity and the "
                "second pH probe are normal. The slaker is making weak slurry."
            ),
            competitors=("feed acidity increase", "pH probe drift", "hard-burned lime"),
        ),
        RootCause(
            id="RC-A3", name="probe_drift", label="pH probe AE-12 drifting low",
            symptom="S1", layer=7, component="AE-12",
            mechanism=(
                "Lime coating on the glass membrane of the control probe makes it read low. "
                "AIC-12 sees a pH below setpoint and adds lime until the false reading is back "
                "on target, so the real pH climbs above 10 and lime is wasted."
            ),
            build=_probe_drift, grade="Medium",
            evidence=(
                Evidence("AIT-13", "rises", "the second probe reads higher and higher than AE-12",
                         rules_in=("RC-A3",), rules_out=("RC-A1", "RC-A2", "RC-A4")),
                Evidence("AIC-12.PV", "flat", "the control reading sits on setpoint"),
                Evidence("CALC-DOSE", "rises", "more CaO per cubic metre, really added",
                         rules_out=("RC-A2",)),
                Evidence("AIT-10", "flat", "the water is unchanged", rules_out=("RC-A1",)),
                Evidence("DIT-1", "flat", "slurry strength normal", rules_out=("RC-A2",)),
            ),
            walkthrough=(
                "`AIC-12.PV` sits on 10.0 throughout, but the second probe `AIT-13` in the same "
                "tank creeps up to about 10.3 over several days. The lime dose `CALC-DOSE` rises "
                "over the same days with the feed conductivity `AIT-10` and slurry density "
                "`DIT-1` unchanged, so nothing about the water or the slurry explains the extra "
                "lime. More lime in unchanged water must raise the pH, which is what `AIT-13` "
                "shows. The control probe AE-12 is reading low."
            ),
            competitors=("feed acidity increase", "weak slurry", "hard-burned lime"),
        ),
        RootCause(
            id="RC-A4", name="hard_burned", label="Hard-burned lime, slow dissolution",
            symptom="S1", layer=4, component="quicklime supply",
            mechanism=(
                "A delivery of over-burned quicklime slakes to coarser, less reactive "
                "hydrate. It dissolves more slowly in the reactor, so more of it leaves in "
                "the overflow undissolved and more has to be fed for the same pH."
            ),
            build=_hard_burned, grade="Hard",
            evidence=(
                Evidence("CALC-DOSE", "rises", "more CaO per cubic metre of water",
                         rules_out=("RC-A2",)),
                Evidence("AIT-10", "flat", "the water is unchanged", rules_out=("RC-A1",)),
                Evidence("DIT-1", "flat", "slurry strength normal", rules_out=("RC-A2",)),
                Evidence("AIT-13", "flat", "both probes agree", rules_out=("RC-A3",)),
                Evidence("FIC-11.SP", "rises", "the pH master asks for more slurry"),
            ),
            walkthrough=(
                "pH holds while the slurry flow and the lime dose `CALC-DOSE` rise over a "
                "couple of days. The water has not changed (`AIT-10` flat), the slurry is as "
                "dense as normal (`DIT-1` flat) and both pH probes agree, so more lime is "
                "really being added to the same water to reach the same pH. The lime is "
                "doing less work per kilogram: it is not dissolving in the time it spends in "
                "the reactor. That points at the lime itself."
            ),
            competitors=("feed acidity increase", "weak slurry", "pH probe drift"),
        ),

        # -- S2 ------------------------------------------------------------
        RootCause(
            id="RC-B1", name="stator_wear", label="Injection Pump 1 stator wear",
            symptom="S2", layer=6, component="Injection Pump 1",
            mechanism=(
                "The elastomer stator of the progressive cavity pump wears, so more slurry "
                "slips back past the rotor. FIC-11 runs the pump faster to hold the flow."
            ),
            build=_stator_wear, grade="Medium",
            evidence=(
                Evidence("SI-S1", "rises", "the pump runs faster for the same flow",
                         rules_in=("RC-B1", "RC-B2"), rules_out=("RC-B3",)),
                Evidence("CALC-PUMPEFF", "falls", "less slurry per revolution"),
                Evidence("PIT-11", "flat", "discharge pressure normal", rules_out=("RC-B2",)),
                Evidence("CALC-DOSE", "flat", "the lime delivered is unchanged",
                         rules_out=("RC-B3",)),
            ),
            walkthrough=(
                "The slurry flow `FIC-11.PV` holds its setpoint while the pump speed `SI-S1` "
                "climbs over about a week, so `CALC-PUMPEFF` falls. Discharge pressure "
                "`PIT-11` is unchanged, so the line is not restricting the pump, and the dose "
                "`CALC-DOSE` and pH are unchanged, so the flowmeter is telling the truth. The "
                "pump is slipping internally: the stator is worn."
            ),
            competitors=("scaled slurry line", "slurry flowmeter reading low"),
        ),
        RootCause(
            id="RC-B2", name="ls_scale", label="Lime scale building in 4\"-LS-011",
            symptom="S2", layer=6, component="4\"-LS-011 injection line",
            mechanism=(
                "Calcite scale builds in the slurry line to the reactor and raises its "
                "resistance. The pump must make more pressure, which raises its slip, so it "
                "runs faster and draws more power for the same flow."
            ),
            build=_ls_scale, grade="Medium",
            evidence=(
                Evidence("PIT-11", "rises", "the pump works against more resistance",
                         rules_in=("RC-B2",), rules_out=("RC-B1", "RC-B3")),
                Evidence("JI-S1", "rises", "more power at the higher pressure"),
                Evidence("SI-S1", "rises", "slip rises with pressure", rules_out=("RC-B3",)),
                Evidence("CALC-PUMPEFF", "falls", "less slurry per revolution"),
            ),
            walkthrough=(
                "The pump speed `SI-S1` creeps up at constant slurry flow, and the discharge "
                "pressure `PIT-11` rises steeply over the same days, with motor power `JI-S1` "
                "following it. The pump is working against a growing restriction downstream. "
                "Scale is building in the 4\" injection line."
            ),
            competitors=("stator wear", "slurry flowmeter reading low"),
        ),
        RootCause(
            id="RC-B3", name="slurry_meter_low", label="Slurry magmeter FIT-11 reading low",
            symptom="S2", layer=7, component="FIT-11",
            mechanism=(
                "Scale on the magmeter electrodes makes FIT-11 read low. The pH loop sets "
                "the real slurry flow, so the pump speed does not change; the measured flow "
                "and every calculation built on it fall."
            ),
            build=_slurry_meter_low, grade="Medium",
            evidence=(
                Evidence("CALC-PUMPEFF", "falls", "measured flow per revolution falls"),
                Evidence("SI-S1", "flat", "the pump speed is unchanged",
                         rules_in=("RC-B3",), rules_out=("RC-B1", "RC-B2")),
                Evidence("PIT-11", "flat", "discharge pressure normal", rules_out=("RC-B2",)),
                Evidence("CALC-DOSE", "falls", "the calculated dose drops although pH holds",
                         rules_in=("RC-B3",), rules_out=("RC-B1", "RC-B2")),
                Evidence("FIC-11.SP", "falls", "the pH master lowers the setpoint to keep the "
                                               "real lime unchanged"),
            ),
            walkthrough=(
                "The measured slurry flow and its setpoint drift down over several days while "
                "pH holds and the pump speed `SI-S1` and pressure `PIT-11` stay where they "
                "were. The pump is turning at the same speed against the same pressure, so it "
                "is delivering the same slurry, and the pH confirms the lime is unchanged. Only "
                "the meter reading has fallen, taking `CALC-DOSE` and `CALC-PUMPEFF` with it. "
                "FIT-11 is reading low."
            ),
            competitors=("stator wear", "scaled slurry line"),
        ),

        # -- S3 ------------------------------------------------------------
        RootCause(
            id="RC-C1", name="drawdown", label="Open pit drawdown",
            symptom="S3", layer=4, component="open pit water level",
            mechanism=(
                "The pit water level falls (pumping exceeds inflow), so the static lift to "
                "the plant grows and the pit pumps run faster for the same flow."
            ),
            build=_drawdown, grade="Easy",
            evidence=(
                Evidence("LIT-PIT", "falls", "the pit water surface is lower",
                         rules_in=("RC-C1",), rules_out=("RC-C2", "RC-C3", "RC-C4")),
                Evidence("PIT-10", "flat", "line friction normal", rules_out=("RC-C3", "RC-C4")),
                Evidence("JI-15", "rises", "more lift, more power"),
                Evidence("SI-15", "rises", "pumps run faster"),
            ),
            walkthrough=(
                "Feed flow holds while the pit pump speed `SI-15` and power `JI-15` rise over "
                "a few days. The pit elevation `LIT-PIT` falls by several metres over the same "
                "days, and the header pressure `PIT-10` is normal, so the line is not the "
                "cause. The pumps are lifting the water further."
            ),
            competitors=("impeller wear", "feed line scale", "feed flowmeter reading low"),
        ),
        RootCause(
            id="RC-C2", name="impeller_wear", label="Pit pump impeller wear",
            symptom="S3", layer=6, component="pit pumps PU-15 / PU-2",
            mechanism=(
                "Abrasive solids in the pit water wear the impellers and wear rings. The "
                "pumps make less head at a given speed and lose efficiency, so they run "
                "faster and draw disproportionately more power."
            ),
            build=_impeller_wear, grade="Medium",
            evidence=(
                Evidence("SI-15", "rises", "pumps run faster"),
                Evidence("JI-15", "rises", "more power for the same hydraulic work"),
                Evidence("LIT-PIT", "flat", "pit level normal", rules_out=("RC-C1",)),
                Evidence("PIT-10", "flat", "line friction normal", rules_out=("RC-C3", "RC-C4")),
            ),
            walkthrough=(
                "The pit pump speed `SI-15` and power `JI-15` rise over a week at constant feed "
                "flow. The pit level `LIT-PIT` is steady, so the lift has not grown, and the "
                "header pressure `PIT-10` is steady, so the line resistance and the true flow "
                "have not changed. The duty on the pumps is the same; the pumps have lost "
                "head and efficiency."
            ),
            competitors=("pit drawdown", "feed line scale", "feed flowmeter reading low"),
        ),
        RootCause(
            id="RC-C3", name="line_scale", label="Scale in the 10\"-CTW-003 feed line",
            symptom="S3", layer=6, component="10\"-CTW-003 feed line",
            mechanism=(
                "Iron and gypsum scale builds inside the feed line from the pit to the plant, "
                "raising its friction. The pumps make more head for the same flow."
            ),
            build=_line_scale, grade="Medium",
            evidence=(
                Evidence("PIT-10", "rises", "more friction downstream of the header",
                         rules_in=("RC-C3", "RC-C4"), rules_out=("RC-C1", "RC-C2")),
                Evidence("LIT-12", "flat", "the reactor overflows the same flow",
                         rules_out=("RC-C4",)),
                Evidence("LIT-PIT", "flat", "pit level normal", rules_out=("RC-C1",)),
                Evidence("SI-15", "rises", "pumps run faster"),
            ),
            walkthrough=(
                "Feed flow holds while pump speed and power rise over several days, and the "
                "header pressure `PIT-10` rises with them. Pit level is unchanged. A higher "
                "pressure at the header means either more resistance downstream or more flow. "
                "The reactor level `LIT-12` over the weir and the lime demand are unchanged, "
                "so the flow really is the same. The line has scaled."
            ),
            competitors=("pit drawdown", "impeller wear", "feed flowmeter reading low"),
        ),
        RootCause(
            id="RC-C4", name="feed_meter_low", label="Feed magmeter FIT-1 reading low",
            symptom="S3", layer=7, component="FIT-1",
            mechanism=(
                "FIT-1 reads low (electrode coating). FIC-1 holds the false reading on "
                "setpoint, so the real feed flow rises, and with it the friction, the "
                "reactor level over the weir and the lime demand."
            ),
            build=_feed_meter_low, grade="Hard",
            evidence=(
                Evidence("LIT-12", "rises", "more water really crossing the weir",
                         rules_in=("RC-C4",), rules_out=("RC-C1", "RC-C2", "RC-C3")),
                Evidence("PIT-10", "rises", "more flow, more friction"),
                Evidence("FIC-11.SP", "rises", "more water needs more lime",
                         rules_in=("RC-C4",), rules_out=("RC-C3",)),
                Evidence("LIT-PIT", "flat", "pit level normal", rules_out=("RC-C1",)),
            ),
            walkthrough=(
                "Feed flow holds its setpoint while the pump speed `SI-15`, power `JI-15` and "
                "header pressure `PIT-10` all rise. On their own these look like a scaled line. "
                "But the reactor level `LIT-12` has also risen a little, which only more flow "
                "over the weir can do, and the lime slurry setpoint has risen with the feed "
                "conductivity unchanged, so more water is arriving. The dose `CALC-DOSE`, "
                "computed on the meter's flow, rises. FIT-1 is reading low."
            ),
            competitors=("pit drawdown", "impeller wear", "feed line scale"),
        ),

        # -- S4 ------------------------------------------------------------
        RootCause(
            id="RC-D1", name="ph_manual", label="AIC-12 left in manual",
            symptom="S4", layer=3, component="AIC-12",
            mechanism=(
                "Nothing is wrong with the plant. The pH controller was put in manual and "
                "left there, so the slurry flow setpoint is frozen and the reactor pH "
                "wanders with the water."
            ),
            build=_ph_manual, masked_by_control=False, grade="Easy",
            evidence=(
                Evidence("AIC-12.MODE", "steps", "the mode tag says MAN", rules_in=("RC-D1",),
                         rules_out=("RC-D2", "RC-D3", "RC-D4", "RC-D5")),
                Evidence("FIC-11.SP", "frozen", "the slurry flow setpoint stops moving while "
                                                "the pH drifts; the slurry flow loop itself "
                                                "keeps working", rules_in=("RC-D1",)),
                Evidence("AIC-12.PV", "erratic", "pH wanders with the feed acidity"),
                Evidence("AIT-10", "flat", "no change in the water", rules_out=("RC-D5",)),
            ),
            walkthrough=(
                "Reactor pH starts to wander a few tenths away from 10 and does not come back. "
                "The mode tag `AIC-12.MODE` reads manual from the same moment, and the slurry "
                "flow setpoint `FIC-11.SP` is frozen while the pH drifts. Slurry is still "
                "flowing at that setpoint and the water is normal. The controller is simply "
                "not acting."
            ),
            competitors=("injection pump trip", "slaker transfer pump failure", "probe error",
                         "acid slug"),
        ),
        RootCause(
            id="RC-D2", name="injection_trip", label="Injection Pump 1 drive trip",
            symptom="S4", layer=6, component="Injection Pump 1 drive",
            mechanism=(
                "The injection pump VFD trips. Lime stops at once, the pH falls toward the "
                "feed value, and FIC-11 drives its speed demand to the maximum to no effect."
            ),
            build=_injection_trip, masked_by_control=False, grade="Easy",
            evidence=(
                Evidence("FIC-11.PV", "falls", "slurry flow collapses",
                         rules_in=("RC-D2", "RC-D3")),
                Evidence("JI-S1", "falls", "the motor stops drawing power",
                         rules_in=("RC-D2",), rules_out=("RC-D3",)),
                Evidence("AIC-12.PV", "falls", "no lime, pH falls"),
            ),
            walkthrough=(
                "Slurry flow drops to zero in a scan and motor power `JI-S1` with it, while the "
                "speed demand runs to 100 %. Storage 1 still holds slurry. The drive has "
                "tripped."
            ),
            competitors=("slaker transfer pump failure", "AIC-12 in manual"),
        ),
        RootCause(
            id="RC-D3", name="stp_failure", label="Slaker transfer pump failure",
            symptom="S4", layer=6, component="slaker transfer pump",
            mechanism=(
                "The pump that fills Storage 1 from the slaker loses its capacity (worn or "
                "blocked impeller). Storage 1 drains over hours with LIC-1 at full output, "
                "and once it is empty the injection pump loses suction and lime stops."
            ),
            build=_stp_failure, masked_by_control=False, grade="Easy",
            evidence=(
                Evidence("LIC-1.PV", "falls", "Storage 1 drains", rules_in=("RC-D3",),
                         rules_out=("RC-D1", "RC-D2", "RC-D4", "RC-D5")),
                Evidence("SI-STP", "rises", "the level controller runs the transfer pump "
                                            "flat out"),
                Evidence("AIT-10", "flat", "no change in the water", rules_out=("RC-D5",)),
            ),
            walkthrough=(
                "Storage 1 level `LIC-1.PV` starts falling while the transfer pump speed "
                "`SI-STP` runs to 100 %: the tank is not being filled. Hours later, as the "
                "level reaches the suction, slurry flow and reactor pH collapse together. The "
                "transfer pump has failed."
            ),
            competitors=("injection pump trip", "AIC-12 in manual"),
        ),
        RootCause(
            id="RC-D4", name="probe_offset", label="pH probe AE-12 reading high (step)",
            symptom="S4", layer=7, component="AE-12 reference junction",
            mechanism=(
                "Sulphide or slurry poisons the reference junction of AE-12 and its reading "
                "jumps high. AIC-12 cuts lime to bring the false reading back to setpoint, "
                "so the real pH falls below target."
            ),
            build=_probe_offset, grade="Medium",
            evidence=(
                Evidence("AIT-13", "falls", "the second probe sees the real pH fall",
                         rules_in=("RC-D4",), rules_out=("RC-D1", "RC-D2", "RC-D3", "RC-D5")),
                Evidence("FIC-11.SP", "falls", "the master cuts lime"),
                Evidence("CALC-DOSE", "falls", "less lime per cubic metre"),
                Evidence("AIT-10", "flat", "no change in the water", rules_out=("RC-D5",)),
            ),
            walkthrough=(
                "`AIC-12.PV` jumps up and the controller brings it back to setpoint by cutting "
                "the slurry flow. The second probe `AIT-13` falls by the same amount and stays "
                "there. Nothing about the water changed. The control probe stepped high."
            ),
            competitors=("acid slug", "AIC-12 in manual"),
        ),
        RootCause(
            id="RC-D5", name="acid_slug", label="Acid slug from the pit",
            symptom="S4", layer=4, component="open pit inflow",
            mechanism=(
                "A slug of strongly acidic water (a wall collapse exposing fresh sulphides, "
                "or runoff after rain) reaches the pump intakes. The lime demand jumps "
                "faster than the slow pH loop can follow."
            ),
            build=_acid_slug, masked_by_control=False, grade="Easy",
            evidence=(
                Evidence("AIT-10", "steps", "feed conductivity jumps", rules_in=("RC-D5",),
                         rules_out=("RC-D1", "RC-D2", "RC-D3", "RC-D4")),
                Evidence("AIC-12.PV", "falls", "pH dips before the controller catches up"),
                Evidence("FIC-11.SP", "rises", "the master calls for much more lime"),
                Evidence("SI-S1", "rises", "the injection pump speeds up"),
            ),
        ),

        # -- S5 ------------------------------------------------------------
        RootCause(
            id="RC-E1", name="vortexing", label="Pit pump vortexing",
            symptom="S5", layer=4, component="pit pump suction",
            mechanism=(
                "With low submergence the pit pumps draw air through a surface vortex. Their "
                "head fluctuates and FIC-1 hunts the speed to hold the flow."
            ),
            build=_vortexing, grade="Medium",
            evidence=(
                Evidence("SI-15", "erratic", "the pump speed hunts", rules_in=("RC-E1",),
                         rules_out=("RC-E2", "RC-E3", "RC-E4")),
                Evidence("JI-15", "erratic", "power follows the speed"),
                Evidence("AIT-10", "flat", "the water is steady", rules_out=("RC-E3",)),
                Evidence("DIT-1", "flat", "slurry steady", rules_out=("RC-E2",)),
                Evidence("SI-S1", "flat", "injection pump steady", rules_out=("RC-E4",)),
            ),
            walkthrough=(
                "The pit pump speed `SI-15` and power `JI-15` start to hunt with a period of "
                "about 20 minutes while feed flow is held. Conductivity, slurry density and "
                "the injection pump are steady. The disturbance is entering at the pit pumps "
                "themselves: the pumps are losing head intermittently, the signature of air "
                "drawn in at the suction."
            ),
            competitors=("agitator degraded", "acidity pulsing", "suction blockage"),
        ),
        RootCause(
            id="RC-E2", name="agitator_degraded", label="Storage 1 agitator AG-1 degraded",
            symptom="S5", layer=6, component="Storage 1 agitator AG-1",
            mechanism=(
                "AG-1 loses pumping (worn or broken blade). Solids settle in Storage 1 and the "
                "slurry drawn from the outlet varies in strength, so the lime delivered per "
                "cubic metre of slurry swings and the reactor pH cycles."
            ),
            build=_agitator, grade="Medium",
            evidence=(
                Evidence("JI-A1", "falls", "the agitator draws less power",
                         rules_in=("RC-E2",), rules_out=("RC-E1", "RC-E3", "RC-E4")),
                Evidence("DIT-1", "erratic", "slurry strength at the outlet swings",
                         rules_in=("RC-E2",)),
                Evidence("AIT-10", "flat", "the water is steady", rules_out=("RC-E3",)),
                Evidence("SI-15", "flat", "pit pumps steady", rules_out=("RC-E1",)),
            ),
            walkthrough=(
                "Reactor pH begins to cycle over a couple of hours and the slurry flow setpoint "
                "swings to chase it. The slurry density `DIT-1` cycles with the same period "
                "while the feed conductivity and the pit pumps are steady, so the lime "
                "strength is what varies. Agitator power `JI-A1` has dropped. Storage 1 is "
                "no longer being kept in suspension."
            ),
            competitors=("pit pump vortexing", "acidity pulsing", "suction blockage"),
        ),
        RootCause(
            id="RC-E3", name="acidity_pulsing", label="Feed acidity pulsing",
            symptom="S5", layer=4, component="open pit inflow",
            mechanism=(
                "Acidity at the intakes pulses (an intermittent seep or a sump pumping into "
                "the pit on a cycle). The lime demand pulses and the slow pH loop lags it."
            ),
            build=_acidity_pulsing, grade="Medium",
            evidence=(
                Evidence("AIT-10", "erratic", "feed conductivity cycles first",
                         rules_in=("RC-E3",), rules_out=("RC-E1", "RC-E2", "RC-E4")),
                Evidence("AIC-12.PV", "erratic", "pH cycles"),
                Evidence("DIT-1", "flat", "slurry steady", rules_out=("RC-E2",)),
                Evidence("SI-15", "flat", "pit pumps steady", rules_out=("RC-E1",)),
            ),
            walkthrough=(
                "Reactor pH and the slurry setpoint cycle with a period of about an hour. "
                "The feed conductivity `AIT-10` cycles with the same period and leads the pH, "
                "while the slurry density and pit pumps are steady. The water is arriving "
                "with pulsing acidity."
            ),
            competitors=("pit pump vortexing", "agitator degraded", "suction blockage"),
        ),
        RootCause(
            id="RC-E4", name="suction_block", label="Injection Pump 1 suction partly blocked",
            symptom="S5", layer=6, component="Injection Pump 1 suction",
            mechanism=(
                "Grit or a lump of scale partly blocks the injection pump suction and moves "
                "about, so the pump fills its cavities unevenly. FIC-11 hunts the speed to "
                "hold the flow."
            ),
            build=_suction_block, grade="Medium",
            evidence=(
                Evidence("SI-S1", "erratic", "the injection pump speed hunts",
                         rules_in=("RC-E4",), rules_out=("RC-E1", "RC-E2", "RC-E3")),
                Evidence("CALC-PUMPEFF", "falls", "less slurry per revolution on average"),
                Evidence("DIT-1", "flat", "slurry steady", rules_out=("RC-E2",)),
                Evidence("AIT-10", "flat", "the water is steady", rules_out=("RC-E3",)),
                Evidence("JI-A1", "flat", "agitator normal", rules_out=("RC-E2",)),
            ),
        ),
    ],
)

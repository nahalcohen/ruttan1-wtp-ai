"""RX-1: Ruttan Mine WTP lime neutralisation reactor, pH cascaded onto slurry flow.

Built from ``DESIGN.md``. Pieces:

* ``model.py`` -- the physics (:class:`RuttanLimeReactor`)
* ``tags.py`` -- historian tags and the DCS calculations
* ``loops.py`` -- control loops and disturbance channels
* ``faults.py`` -- the fault catalog, by symptom class
* ``description.py`` -- the plant sections of ``PROCESS_DESCRIPTION.md``
"""

from __future__ import annotations

from historiansim.faults.base import ControlFault
from historiansim.plants.base import BenignEvent, Plant
from historiansim.plants.ruttan_lime_reactor.description import describe
from historiansim.plants.ruttan_lime_reactor.faults import CATALOG
from historiansim.plants.ruttan_lime_reactor.loops import plant_channels, plant_loops
from historiansim.plants.ruttan_lime_reactor.model import RuttanLimeReactor
from historiansim.plants.ruttan_lime_reactor.tags import plant_tags, recompute_dcs_calculations

__all__ = ["PLANT", "RuttanLimeReactor"]


BENIGN_EVENTS = {
    "ph_sp": BenignEvent(
        kind="ph_sp",
        duration_days=(0.75, 1.5),
        build=lambda bid, onset, end: ControlFault(
            id=bid, loop="AIC-12", action="setpoint", onset_s=onset, value=10.4,
            end_s=end, label="planned pH setpoint increase",
        ),
        note="operator raised the reactor pH setpoint on purpose",
        why=(
            "`AIC-12.SP` was raised from 10.0 to 10.4 after a pond sample came back close to "
            "the zinc limit, and later returned. The slurry flow and lime dose rise and both "
            "pH probes follow the setpoint, as the chemistry says they should. Nothing is "
            "abnormal: the setpoint tag shows the change."
        ),
    ),
    "rate_change": BenignEvent(
        kind="rate_change",
        duration_days=(1.0, 2.0),
        build=lambda bid, onset, end: ControlFault(
            id=bid, loop="FIC-1", action="setpoint", onset_s=onset, value=690.0,
            end_s=end, label="planned throughput increase",
        ),
        note="operator raised the treatment rate on purpose",
        why=(
            "`FIC-1.SP` was raised from 625 to 690 m3/h to draw the pit down faster and later "
            "returned. The pit pumps speed up and draw more power, and the lime slurry flow "
            "rises in proportion. A method that flags this as a fault is reacting to an "
            "intended change: the setpoint tag shows it."
        ),
    ),
}


SCENARIOS = {
    "ruttan-rca": {
        "recipe": "rca-benchmark",
        # Neutral on purpose: this string is written into the shipped manifest.
        "description": "RX-1 Ruttan Mine WTP lime neutralisation reactor, 90 day historian extract.",
        # Nine causes, no failed component repeated, all five symptom classes
        # and four injection layers. Each sits beside at least two
        # same-symptom competitors that do not occur.
        "cause_ids": [
            "RC-B1",   # S2  injection pump stator wear
            "RC-A2",   # S1  weak slurry from the slaker
            "RC-E1",   # S5  pit pump vortexing
            "RC-C3",   # S3  feed line scale
            "RC-A3",   # S1  pH probe drifting low
            "RC-D3",   # S4  slaker transfer pump failure
            "RC-E2",   # S5  Storage 1 agitator degraded
            "RC-C4",   # S3  feed magmeter reading low
            "RC-D1",   # S4  AIC-12 left in manual
        ],
        "severities": [
            "moderate", "moderate", "moderate", "moderate", "subtle",
            "obvious", "moderate", "subtle", "obvious",
        ],
        "benign_kinds": ["ph_sp", "rate_change"],
    },
    "ruttan-clean": {
        "description": (
            "RX-1 with no injected faults: only weather, water and lime variability, "
            "and normal operator activity. Measures false positives."
        ),
        "n_faults": 0,
        "n_benign": 3,
        "background_fouling": False,
    },
}


PLANT = Plant(
    name="ruttan_lime_reactor",
    equipment="RX-1",
    summary="Ruttan Mine WTP lime neutralisation reactor treating acid mine drainage, "
            "pH cascaded onto lime slurry flow, VFD pit pumps",
    unit_cls=RuttanLimeReactor,
    tags=plant_tags,
    loops=plant_loops,
    channels=plant_channels,
    catalog=CATALOG,
    describe=describe,
    scenarios=SCENARIOS,
    recompute_calcs=recompute_dcs_calculations,
    benign_events=BENIGN_EVENTS,
    default_benign_kinds=("ph_sp", "rate_change"),
    # AIT-13 is the only tag that separates a drifting control probe from a real
    # change in lime demand; DIT-1 the only one that sees the slurry strength.
    hard_mode_withheld=("AIT-13", "DIT-1"),
    mass_balance=None,
    background_notes=(
        "slow pH probe calibration drift (the gap between the two reactor pH probes "
        "wanders by a few hundredths over the record)"
    ),
)

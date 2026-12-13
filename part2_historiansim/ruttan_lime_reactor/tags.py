"""Historian tags of RX-1, and its DCS calculations."""

from __future__ import annotations

import numpy as np

from historiansim.plants.ruttan_lime_reactor.model import CAO_PER_CAOH2, RHO_CAOH2, RHO_W
from historiansim.tags import TagSpec

__all__ = ["plant_tags", "recompute_dcs_calculations"]

#: Injection Pump 1 displacement at full speed, m3/h, as configured in the DCS.
PC_DISPLACEMENT = 11.4


def _loop(name, desc, units, lo, hi, instrument, source, node, op_desc, sp_desc):
    return [
        TagSpec(f"{name}.PV", desc, units, lo, hi, instrument, "PV",
                source=source, loop=name, node=node),
        TagSpec(f"{name}.SP", sp_desc, units, lo, hi, "status", "SP",
                source=f"{name}.SP", loop=name, node=node),
        TagSpec(f"{name}.OP", op_desc, "%", 0, 100, "valve", "OP",
                source=f"{name}.OP", loop=name, node=node),
        TagSpec(f"{name}.MODE", f"{desc} controller mode", "-", 0, 2, "status", "MODE",
                source=f"{name}.MODE", loop=name, node=node),
    ]


def plant_tags() -> list[TagSpec]:
    """The tags of the Reactor 1 train: feed, lime slurry system and reactor."""
    return [
        *_loop("FIC-1", "AMD feed flow to Reactor 1, FIT-1", "m3/h", 0, 1500, "flow",
               "FT-1", "NODE-PS", "Pit pump VFD SC-15 speed demand",
               "AMD feed flow setpoint"),
        *_loop("AIC-12", "Reactor 1 pH, AE-12", "pH", 0, 14, "ph",
               "AT-12", "NODE-RX", "pH controller output (lime slurry flow demand)",
               "Reactor 1 pH setpoint"),
        *_loop("FIC-11", "Lime slurry flow to Reactor 1, FIT-11", "m3/h", -1, 12, "flow",
               "FT-11", "NODE-LS", "Injection Pump 1 VFD SC-S1 speed demand",
               "Lime slurry flow setpoint"),
        *_loop("LIC-1", "Storage 1 level, LT-1", "m", 0, 5, "level",
               "LT-1", "NODE-LS", "Slaker transfer pump VFD speed demand",
               "Storage 1 level setpoint"),

        # -- drive speed feedback from the VFDs
        TagSpec("SI-15", "Pit pump PU-15 / PU-2 VFD speed feedback", "%", 0, 100, "valve",
                "IND", source="SC-15", node="NODE-PS"),
        TagSpec("SI-S1", "Injection Pump 1 VFD speed feedback", "%", 0, 100, "valve",
                "IND", source="SC-S1", node="NODE-LS"),
        TagSpec("SI-STP", "Slaker transfer pump VFD speed feedback", "%", 0, 100, "valve",
                "IND", source="SC-STP", node="NODE-LS"),

        # -- feed side
        TagSpec("PIT-10", "AMD header pressure at pit rim, 10\"-CTW-003", "bar(g)", 0, 3,
                "pressure", "IND", source="PT-10", node="NODE-PS"),
        TagSpec("AIT-10", "AMD feed conductivity", "uS/cm", 0, 10000, "temperature",
                "IND", source="AT-10", node="NODE-RX"),
        TagSpec("TI-10", "AMD feed temperature", "degC", -5, 35, "temperature",
                "IND", source="TT-10", node="NODE-RX"),
        TagSpec("LIT-PIT", "Open pit water elevation", "m", 255, 275, "level",
                "IND", source="LT-PIT", node="NODE-PS"),
        TagSpec("JI-15", "Pit pump pair motor power", "kW", 0, 250, "power",
                "IND", source="JT-15", node="NODE-PS"),

        # -- reactor
        TagSpec("AIT-13", "Reactor 1 pH, second probe", "pH", 0, 14, "ph",
                "IND", source="AT-12", node="NODE-RX"),
        TagSpec("TI-12", "Reactor 1 temperature (pH probe element)", "degC", -5, 35,
                "temperature", "IND", source="TT-12", node="NODE-RX"),
        TagSpec("LIT-12", "Reactor 1 level", "m", 0, 3.5, "level",
                "IND", source="LT-12", node="NODE-RX"),

        # -- lime slurry system
        TagSpec("PIT-11", "Injection Pump 1 discharge pressure, 4\"-LS-011", "bar(g)", 0, 4,
                "pressure", "IND", source="PT-11", node="NODE-LS"),
        TagSpec("DIT-1", "Lime slurry density, Storage 1 outlet", "kg/m3", 1000, 1300,
                "level", "IND", source="DT-1", node="NODE-LS"),
        TagSpec("JI-S1", "Injection Pump 1 motor power", "kW", 0, 15, "power",
                "IND", source="JT-S1", node="NODE-LS"),
        TagSpec("JI-A1", "Storage 1 agitator AG-1 motor power", "kW", 0, 15, "power",
                "IND", source="JT-A1", node="NODE-LS"),
        TagSpec("TI-901", "Ambient temperature", "degC", -40, 40, "temperature",
                "IND", source="TI-901", node="NODE-RX"),

        # -- DCS calculations, rebuilt from measured tags (never from truth)
        TagSpec("CALC-DOSE", "Lime dose, kg CaO per m3 of AMD treated", "kg/m3", 0, 3,
                "calculated", "CALC", source="CALC-DOSE", node="NODE-LS"),
        TagSpec("CALC-PUMPEFF", "Injection Pump 1 volumetric efficiency, measured flow "
                "over displacement", "%", 0, 120, "calculated", "CALC",
                source="CALC-PUMPEFF", node="NODE-LS"),
    ]


def recompute_dcs_calculations(values: dict, params: dict | None = None) -> None:
    """Rebuild the CALC-* tags from measured tags, in place.

    The DCS only has the transmitter readings, so every derived value inherits
    their errors.
    """
    q_feed = values.get("FIC-1.PV")
    q_slurry = values.get("FIC-11.PV")
    rho = values.get("DIT-1")
    speed = values.get("SI-S1")

    if q_feed is not None and q_slurry is not None and rho is not None:
        rho_c = np.clip(rho, RHO_W, 1600.0)
        w = (1.0 - RHO_W / rho_c) / (1.0 - RHO_W / RHO_CAOH2)
        values["CALC-DOSE"] = (q_slurry * rho_c * w * CAO_PER_CAOH2
                               / np.maximum(q_feed, 1.0))
    if q_slurry is not None and speed is not None:
        values["CALC-PUMPEFF"] = 100.0 * q_slurry / np.maximum(
            PC_DISPLACEMENT * speed / 100.0, 0.05)

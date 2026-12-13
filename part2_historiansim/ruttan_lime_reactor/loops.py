"""Control loops and disturbance channels of RX-1."""

from __future__ import annotations

from historiansim.config.schema import ChannelConfig, LoopConfig
from historiansim.plants.ruttan_lime_reactor.model import RuttanLimeReactor

__all__ = ["DESIGN_D", "DESIGN_TARGETS", "design_point", "plant_loops", "plant_channels"]

#: Design-point disturbance vector, SI units (slaker solids as a fraction).
DESIGN_D = {
    "T_amb": 20.0,
    "T_feed": 14.0,
    "s_feed": 1.0,
    "w_slaker": 0.15,
    "lime_react": 1.0,
    "z_pit": 265.0,
    "pit_suction": 1.0,
}

#: pv_source -> setpoint at design.
DESIGN_TARGETS = {"FT-1": 625.0, "AT-12": 10.0, "LT-1": 2.5}

#: FIC-11 setpoint range the pH master writes across (m3/h of slurry).
SLURRY_SP_RANGE = (0.0, 11.0)


def design_point():
    unit = RuttanLimeReactor()
    p = unit.params
    u = unit.steady_inputs(DESIGN_TARGETS, DESIGN_D, p)
    x = unit.steady_state(u, DESIGN_D, p)
    return unit, u, x, unit.signals(0.0, x, u, DESIGN_D, p)


def plant_loops() -> list[LoopConfig]:
    """Feed flow on pit pump speed; pH cascaded onto slurry flow; Storage 1 level.

    The slurry flow slave's setpoint is the design equilibrium flow, computed,
    so the run opens at rest. The pH master is deliberately slow: the
    titration curve is steep below pH 9.5 and a fast pH loop on lime cycles.
    """
    _, _, _, sig = design_point()
    return [
        LoopConfig(
            name="FIC-1", pv_source="FT-1", mv_tag="SC-15",
            kc=0.00012, ti=12.0, sp=DESIGN_TARGETS["FT-1"], action="reverse",
        ),
        LoopConfig(
            name="AIC-12", pv_source="AT-12", mv_tag="AIC-12.OUT",
            kc=0.04, ti=300.0, sp=DESIGN_TARGETS["AT-12"], action="reverse",
            cascade_to="FIC-11",
        ),
        LoopConfig(
            name="FIC-11", pv_source="FT-11", mv_tag="SC-S1",
            kc=0.03, ti=15.0, sp=float(sig["FT-11"]), action="reverse",
            mode="CAS", sp_limits=SLURRY_SP_RANGE,
        ),
        LoopConfig(
            name="LIC-1", pv_source="LT-1", mv_tag="SC-STP",
            kc=2.0, ti=7200.0, sp=DESIGN_TARGETS["LT-1"], action="reverse",
        ),
    ]


def plant_channels() -> dict[str, ChannelConfig]:
    """Disturbance channels in engineering units (si_divisor converts)."""
    return {
        "T_feed": ChannelConfig(
            mean=14.0, units="degC", description="AMD temperature at the pit pump intakes",
            # Pit surface water follows the weather, heavily damped by the pit volume.
            ambient_coupling=0.25, sigma=0.3, tau_s=8 * 3600.0,
        ),
        "s_feed": ChannelConfig(
            mean=1.0, units="-", description="Feed acidity strength, fraction of design",
            # Stratification in the pit and Ruttan Lake inflow: hours to days.
            sigma=0.015, tau_s=10 * 3600.0,
        ),
        "w_slaker": ChannelConfig(
            mean=15.0, units="wt%", description="Slaker product solids",
            sigma=0.2, tau_s=4 * 3600.0, si_divisor=100.0,
        ),
        "lime_react": ChannelConfig(
            mean=1.0, units="-", description="Quicklime reactivity, truck to truck",
            sigma=0.01, tau_s=24 * 3600.0,
        ),
        "z_pit": ChannelConfig(
            mean=265.0, units="m", description="Open pit water surface elevation",
            sigma=0.12, tau_s=5 * 86400.0,
        ),
        "pit_suction": ChannelConfig(
            mean=1.0, units="-", description="Pit pump suction condition, head fraction",
            sigma=0.002, tau_s=1800.0,
        ),
    }

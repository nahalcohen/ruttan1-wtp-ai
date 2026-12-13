"""RX-1: Reactor 1 of the Ruttan Mine water treatment plant.

Acid mine drainage pumped from the flooded Ruttan open pit is neutralised to
pH about 10 with hydrated lime slurry, precipitating the dissolved metals as
hydroxides. The basis is the KGS Group as-built P&IDs M701 / M702 and the 2024
summary report; ``DESIGN.md`` lists every assumption beyond the drawings.

What makes it a different diagnostic problem from a heated or cooled vessel:

* **pH is strongly nonlinear.** The titration curve is a stack of metal
  hydroxide buffers (Fe(III) near pH 3, Al near 5, Fe(II)/Zn/Cu near 8, Mn and
  Mg near 9 to 10). Around the target the Mn and Mg buffers keep the gain
  moderate: 2 % more lime moves the pH about 0.1.
* **Lime dissolves with a time constant**, so about a tenth of the lime fed
  leaves undissolved. Anything that slows dissolution raises lime demand
  without changing the water.
* **The reagent has its own supply chain** with a 10 h hold-up tank: slaker,
  transfer pump, Storage 1, progressive cavity injection pump. A change in
  slurry strength reaches the reactor slowly, through the tank.
* **The feed comes from 38 m below**, lifted by submersible pumps on a VFD, so
  pit level, pump wear and line friction all show up in pump speed and power.

pH is an algebraic function of the states. It is solved in :meth:`signals`
only: the balances integrate charge (dissolved base ``Z``) and acidity
strength ``s``, never pH itself.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq

from historiansim.plants.unit import UnitModel

__all__ = ["RuttanLimeReactor", "SPECIES", "ph_from_charge", "base_demand"]

G = 9.81
EQ_MASS_CAOH2 = 0.03705     # kg Ca(OH)2 per equivalent
CAO_PER_CAOH2 = 56.08 / 74.09
RHO_CAOH2 = 2240.0          # kg/m3 solid
RHO_W = 1000.0

#: Feed acidity to pH 10 at design strength: (name, eq/m3, pK, steepness).
#: ``pK`` None is free mineral acid, consumed completely at any pH above 3.
SPECIES = (
    ("free acid", 1.0, None, None),
    ("Fe(III)", 6.0, 3.3, 2.0),
    ("Al", 4.5, 5.0, 2.0),
    ("Fe(II)/Zn/Cu", 12.0, 7.8, 1.6),
    ("Mn", 2.0, 9.2, 1.6),
    ("Mg", 6.0, 10.2, 1.8),
)


def pkw(temp_c: float) -> float:
    """Water ionisation constant, Harned and Owen fit."""
    t = temp_c + 273.15
    return 4470.99 / t - 6.0875 + 0.01706 * t


def base_demand(ph: float, s: float, temp_c: float) -> float:
    """Dissolved base, eq/m3, that holds water of acidity strength ``s`` at ``ph``."""
    total = 0.0
    for _, eq, pk, k in SPECIES:
        if pk is None:
            total += eq
        else:
            total += eq / (1.0 + 10.0 ** (-k * (ph - pk)))
    oh = 1000.0 * 10.0 ** (ph - pkw(temp_c))
    h = 1000.0 * 10.0 ** (-ph)
    return s * total + oh - h


def ph_from_charge(z: float, s: float, temp_c: float) -> float:
    """Invert the titration curve. Monotone in pH, so a bracketed root is safe."""
    return brentq(lambda ph: base_demand(ph, s, temp_c) - z, -1.0, 14.5, xtol=1e-7)


def slurry_density(w: float) -> float:
    w = min(max(w, 0.0), 0.6)
    return 1.0 / (w / RHO_CAOH2 + (1.0 - w) / RHO_W)


def slurry_eq(w: float) -> float:
    """Equivalents of base per m3 of slurry."""
    return slurry_density(w) * max(w, 0.0) / EQ_MASS_CAOH2


class RuttanLimeReactor(UnitModel):
    name = "ruttan_lime_reactor"
    state_names = ("h", "s", "Z", "L", "hs", "ws")
    mv_names = ("SC-15", "SC-S1", "SC-STP")
    disturbance_names = (
        "T_amb", "T_feed", "s_feed", "w_slaker", "lime_react", "z_pit", "pit_suction",
    )

    @staticmethod
    def default_params() -> dict[str, float]:
        return {
            # -- reactor RX-1 (20,000 USgal tank, overflow weir)
            "area": 30.0,                # m2
            "h_weir": 2.10,              # m, weir crest
            "Cw": 1.84,                  # sharp-crested weir coefficient, SI
            "Lw": 1.0,                   # m, effective weir length
            "kd0": 1.0 / 45.0,           # 1/s, lime dissolution at 14 degC
            "kd_temp": 1.03,             # per kelvin
            # -- pit pumps PU-15 / PU-2 as an equivalent pair on VFD SC-15
            "H0": 85.0,                  # m, shut-off head at full speed
            "b_pump": 2.8 / (625 / 3600) ** 2,    # m per (m3/s)^2, pump internal loss
            "K_line": 6.8 / (625 / 3600) ** 2,    # m per (m3/s)^2, risers and 10"-CTW-003
            "z_wtp": 303.0,              # m, delivery elevation at the reactor
            "z_hdr": 300.0,              # m, pit rim header where PIT-10 sits
            "K_hdr": 1.0,                # share of line friction downstream of PIT-10
            "eta_pump": 0.72,            # wire to water at design
            "cond0": 3000.0,             # uS/cm feed conductivity at design strength
            # -- lime slurry injection pump 1 (progressive cavity) on VFD SC-S1
            "D_pc": 11.4 / 3600,         # m3/s at full speed, no slip
            "slip0": 0.03,               # volumetric slip at design pressure
            "dP_static": 0.55,           # bar, lift into the reactor
            "K_ls": 0.45 / (4.3 / 3600) ** 2,   # bar per (m3/s)^2, 4"-LS-011
            "P_pc_fric": 3.0,            # kW rotor-stator friction at full speed
            "eta_pc": 0.65,
            # -- slaker transfer pump on VFD SC-STP, Storage 1, agitator AG-1
            "Q_stp_max": 10.0 / 3600,    # m3/s
            "area_s": 16.6,              # m2
            "h_suction": 0.35,           # m, injection pump loses suction below this
            "h_nozzle": 0.15,            # m, outlet nozzle above the tank floor
            "hs_design": 2.5,            # m, Storage 1 normal level
            "P_ag": 7.5,                 # kW agitator AG-1 at design
            "strat": 0.6,                # outlet solids shortfall per unit agitator loss
            # -- fault handles
            "stator_wear": 0.0,          # added slip multiplier (worn stator)
            "ls_scale": 0.0,             # added fraction on 4"-LS-011 resistance
            "line_scale": 0.0,           # added fraction on feed line friction
            "impeller_wear": 0.0,        # fraction of pit pump head lost
            "lime_factor": 1.0,          # dissolution rate multiplier (hard-burned lime)
            "stp_factor": 1.0,           # slaker transfer pump surviving capacity
            "inj_avail": 1.0,            # injection pump drive running (1) or tripped (0)
            "ag_loss": 0.0,              # AG-1 lost pumping capacity, fraction
            "suction_block": 0.0,        # injection pump suction restriction, fraction
        }

    def validate_params(self, p):
        for key in ("area", "area_s", "H0", "D_pc", "Q_stp_max", "kd0"):
            if p[key] <= 0:
                raise ValueError(f"{key} must be positive")

    # -- building blocks --------------------------------------------------

    def kd(self, d: dict, p: dict) -> float:
        return (p["kd0"] * max(p["lime_factor"], 0.02) * d["lime_react"]
                * p["kd_temp"] ** (d["T_feed"] - 14.0))

    def weir_flow(self, h: float, p: dict) -> float:
        head = max(h - p["h_weir"], 0.0)
        return p["Cw"] * p["Lw"] * head ** 1.5

    def feed_flow(self, n: float, d: dict, p: dict) -> float:
        """Pit pump pair against the static lift and line friction, m3/s."""
        h0 = p["H0"] * (1.0 - p["impeller_wear"]) * d["pit_suction"]
        static = p["z_wtp"] - d["z_pit"]
        k = p["b_pump"] + p["K_line"] * (1.0 + p["line_scale"])
        head = h0 * max(n, 0.0) ** 2 - static
        return math.sqrt(head / k) if head > 0 else 0.0

    def pump_head(self, q: float, p: dict, d: dict) -> float:
        return (p["z_wtp"] - d["z_pit"]) + p["K_line"] * (1.0 + p["line_scale"]) * q * q

    def pit_pump_power(self, q: float, d: dict, p: dict) -> float:
        """Motor power, kW. Wear costs efficiency as well as head."""
        eta = p["eta_pump"] * (1.0 - 1.5 * p["impeller_wear"])
        return RHO_W * G * q * self.pump_head(q, p, d) / max(eta, 0.2) / 1000.0 + 4.0

    def slurry_dp(self, q: float, p: dict) -> float:
        return p["dP_static"] + p["K_ls"] * (1.0 + p["ls_scale"]) * q * q

    def suction_factor(self, hs: float, p: dict) -> float:
        """Injection pump starves as Storage 1 runs dry."""
        x = (hs - p["h_nozzle"]) / (p["h_suction"] - p["h_nozzle"])
        return 1.0 if x >= 1.0 else max(x, 0.0) ** 2

    def slurry_flow(self, n: float, hs: float, p: dict) -> float:
        """Progressive cavity pump: displacement less pressure-driven slip, m3/s."""
        disp = (p["D_pc"] * max(n, 0.0) * p["inj_avail"]
                * (1.0 - p["suction_block"]) * self.suction_factor(hs, p))
        if disp <= 0.0:
            return 0.0
        dp0 = self.slurry_dp(4.3 / 3600, {**p, "ls_scale": 0.0})
        q = disp
        for _ in range(3):           # slip depends on the pressure the flow makes
            slip = p["slip0"] * (1.0 + p["stator_wear"]) * (self.slurry_dp(q, p) / dp0) ** 1.5
            q = disp * max(1.0 - slip, 0.0)
        return q

    def pc_pump_power(self, n: float, q: float, p: dict) -> float:
        dp = self.slurry_dp(q, p) if q > 0 else 0.0
        hyd = dp * 1e5 * p["D_pc"] * max(n, 0.0) * p["inj_avail"] / p["eta_pc"] / 1000.0
        fric = p["P_pc_fric"] * max(n, 0.0) * p["inj_avail"] / (1.0 + 0.5 * p["stator_wear"])
        return hyd + fric

    def outlet_solids(self, ws: float, p: dict) -> float:
        """Solids fraction drawn off Storage 1. A weak agitator lets solids settle."""
        return ws * (1.0 - p["strat"] * max(p["ag_loss"], 0.0))

    def _flows(self, x, u, d, p):
        h, hs, ws = x[0], x[4], x[5]
        qf = self.feed_flow(u["SC-15"], d, p)
        qs = self.slurry_flow(u["SC-S1"], hs, p)
        qstp = p["Q_stp_max"] * min(max(u["SC-STP"], 0.0), 1.0) * max(p["stp_factor"], 0.0)
        qout = self.weir_flow(h, p)
        return qf, qs, qstp, qout

    # -- physics ----------------------------------------------------------

    def derivatives(self, t, x, u, d, p) -> np.ndarray:
        h, s, z, lime, hs, ws = x
        h_eff = max(h, 0.05)
        vol = p["area"] * h_eff
        qf, qs, qstp, qout = self._flows(x, u, d, p)
        qin = qf + qs
        kd = self.kd(d, p)
        w_out = self.outlet_solids(ws, p)
        dh = (qin - qout) / p["area"]
        ds = (qf * d["s_feed"] - qin * s) / vol
        dz = kd * lime - qin * z / vol
        dl = qs * slurry_eq(w_out) / vol - kd * lime - qin * lime / vol
        dhs = (qstp - qs) / p["area_s"]
        hold = p["area_s"] * max(hs, 0.05)
        dws = (qstp * (d["w_slaker"] - ws) - qs * (w_out - ws)) / hold
        return np.array((dh, ds, dz, dl, dhs, dws))

    # -- observables ------------------------------------------------------

    def signals(self, t, x, u, d, p) -> dict[str, float]:
        h, s, z, lime, hs, ws = (float(v) for v in x)
        qf, qs, qstp, qout = self._flows(x, u, d, p)
        temp = d["T_feed"]
        ph = ph_from_charge(z, s, temp)
        w_out = self.outlet_solids(ws, p)
        q_dp = self.slurry_dp(qs, p) if qs > 0 else p["dP_static"] * 0.2
        k_line = p["K_line"] * (1.0 + p["line_scale"])
        p_hdr = RHO_W * G * ((p["z_wtp"] - p["z_hdr"]) + p["K_hdr"] * k_line * qf * qf) / 1e5
        return {
            "FT-1": qf * 3600.0,
            "AT-12": ph,
            "FT-11": qs * 3600.0,
            "LT-1": hs,
            "LT-12": h,
            "TT-12": temp,
            "TT-10": temp,
            "AT-10": p["cond0"] * (0.25 + 0.75 * d["s_feed"]),
            "PT-10": p_hdr,
            "PT-11": q_dp,
            "DT-1": slurry_density(w_out),
            "LT-PIT": d["z_pit"],
            "JT-15": self.pit_pump_power(qf, d, p),
            "JT-S1": self.pc_pump_power(u["SC-S1"], qs, p),
            "JT-A1": p["P_ag"] * (0.35 + 0.65 * (1.0 - max(p["ag_loss"], 0.0))),
            "FT-STP": qstp * 3600.0,
            "TI-901": d["T_amb"],
            "CALC-DOSE": qs * slurry_density(w_out) * w_out * CAO_PER_CAOH2 / max(qf, 1e-9),
            "CALC-PUMPEFF": 100.0 * qs / max(p["D_pc"] * max(u["SC-S1"], 0.0), 1e-9 / 3600),
        }

    # -- equilibrium ------------------------------------------------------

    def _reactor_balance(self, qf, qs, w_out, d, p):
        """Steady level, strength, dissolved base and solid lime for given flows."""
        qin = qf + qs
        h = p["h_weir"] + (qin / (p["Cw"] * p["Lw"])) ** (2.0 / 3.0)
        vol = p["area"] * h
        kd = self.kd(d, p)
        s = qf * d["s_feed"] / qin
        lime = qs * slurry_eq(w_out) / (kd * vol + qin)
        z = kd * lime * vol / qin
        return h, s, z, lime

    def steady_inputs(self, targets, d, p) -> dict[str, float]:
        """Speeds that hold feed flow, reactor pH and Storage 1 level.

        ``targets`` gives ``FT-1`` (m3/h), ``AT-12`` (pH) and ``LT-1`` (m).
        """
        qf = targets["FT-1"] / 3600.0
        ph = targets["AT-12"]
        w_out = self.outlet_solids(self._ws_steady(d, p), p)

        def miss(qs):
            _, s, z, _ = self._reactor_balance(qf, qs, w_out, d, p)
            return z - base_demand(ph, s, d["T_feed"])

        qs = brentq(miss, 1e-6, 0.2 * qf, xtol=1e-12)
        hs = targets["LT-1"]

        n_inj = brentq(lambda n: self.slurry_flow(n, hs, p) - qs, 1e-4, 1.0, xtol=1e-12)
        h0 = p["H0"] * (1.0 - p["impeller_wear"]) * d["pit_suction"]
        k = p["b_pump"] + p["K_line"] * (1.0 + p["line_scale"])
        n15 = math.sqrt(((p["z_wtp"] - d["z_pit"]) + k * qf * qf) / h0)
        n_stp = qs / (p["Q_stp_max"] * p["stp_factor"])
        return {"SC-15": n15, "SC-S1": n_inj, "SC-STP": n_stp}

    def _ws_steady(self, d, p):
        return d["w_slaker"] / (1.0 - p["strat"] * max(p["ag_loss"], 0.0))

    def steady_state(self, u, d, p) -> np.ndarray:
        qf = self.feed_flow(u["SC-15"], d, p)
        ws = self._ws_steady(d, p)
        w_out = self.outlet_solids(ws, p)
        # Storage 1 level is integrating; place it where the injection pump has suction.
        hs = p["hs_design"]
        qs = self.slurry_flow(u["SC-S1"], hs, p)
        h, s, z, lime = self._reactor_balance(qf, qs, w_out, d, p)
        return np.array([h, s, z, lime, hs, ws])

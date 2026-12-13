# HistorianSim plant: `ruttan_lime_reactor`

Reactor 1 of the Ruttan Mine WTP as a HistorianSim plant
(https://github.com/ScottDuncanAI/HistorianSim).

To use it, copy `ruttan_lime_reactor/` into `src/historiansim/plants/` of a
HistorianSim checkout and apply `engine_ph_instrument.patch` (adds a generic pH
probe instrument class). Then:

    historiansim check-plant ruttan_lime_reactor
    historiansim generate ruttan-rca --seed 7 --out output

`ruttan_lime_reactor/DESIGN.md` is the approved design; `pfd/` holds the PFD.

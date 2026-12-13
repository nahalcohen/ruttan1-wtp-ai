# Ruttan Mine WTP: P&ID knowledge graph and historian simulation

Work on the Ruttan Mine Site water treatment plant (Manitoba), from the KGS Group
as-built P&IDs M701 and M702 (rev 0, 2023), Appendix A of the 2025 report to the
Manitoba ECC.

## Part 1: P&ID to knowledge graph (`part1_pid_knowledge_graph/`)

- `Ruttan_WTP_Equipment_and_Instrument_List.xlsx`: equipment list, instrument list,
  control loops, line list and QA open items.
- `kg/`: the knowledge graph (`graph.json`, `graph.duckdb`, DEXPI 2.0.1 export,
  QA report and summary). 367 nodes, 532 edges; 0 QA errors.
- `extract/`, `scripts/`, `manifest.json`: the page extractions and the scripts that
  built them.

## Part 2: historian simulation of Reactor 1 (`part2_historiansim/`)

A HistorianSim plant, `ruttan_lime_reactor`: Reactor 1 with its pit pumps, lime
slurry system and pH cascade, a 20-cause fault catalog and a 90-day benchmark
scenario `ruttan-rca`. The generated dataset and its validation (plots, blind test 25/27) are in `part2_historiansim/dataset/`.

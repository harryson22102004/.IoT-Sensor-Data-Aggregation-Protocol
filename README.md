# IoT Sensor Data Aggregation Protocol

A reproducible Python simulation of a cluster-based wireless sensor network (WSN).

## What is implemented
- Versioned binary sensor packets with node ID, sequence number, temperature and battery fields.
- Truncated SHA-256 integrity tag; corrupted packets are rejected during decoding.
- Deterministic cluster simulation with one cluster head and multiple sensor nodes.
- Per-round aggregation summaries and simple battery-consumption modelling.

## Run
```bash
PYTHONPATH=src python -m wsn.simulation
```
The simulation module exposes `run_simulation(node_count=10, rounds=5)` for experiments.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Python 3.10+, standard library only. This is a software simulation, not a deployed radio network.

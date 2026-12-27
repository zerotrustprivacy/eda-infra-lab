# EDA / CAD Infrastructure Home Lab

A hands-on home lab simulating a semiconductor compute farm, EDA license observability stack, and automated cluster health monitoring—built on Linux (WSL2 Ubuntu) to mirror production HPC/CAD environments.

## Architecture & Tech Stack
* **HPC Scheduling:** Slurm (`slurmctld`, `slurmd`), Munge authentication
* **EDA Workload:** Verilator (Verilog RTL simulation)
* **Observability:** Docker Compose, Prometheus, Grafana, Python (custom mock FlexLM exporter)
* **Automation:** Python, Bash, Cron

<img width="1017" height="662" alt="Screenshot 2026-12-26 175646" src="https://github.com/user-attachments/assets/9d6ece1a-1f11-4f28-a8e7-5150de919939" />

## Project Structure
```text
eda-lab/
├── automation/
│   └── slurm_watchdog.py     # Polls sinfo/squeue to detect down/drained nodes
├── monitoring/
│   ├── docker-compose.yml    # Orchestrates Prometheus, Grafana, and exporter
│   ├── mock_flexlm.py        # Exposes simulated VCS & Xcelium license metrics
│   └── prometheus.yml        # Scrape configuration (5s interval)
├── counter.v                 # Sample Verilog RTL design
├── run_verilator.sh          # Slurm batch script for RTL simulation
└── test_sim.sh               # Parallel Slurm job array test

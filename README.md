# EDA / CAD Infrastructure Home Lab

A hands-on home lab simulating a semiconductor compute farm, EDA license observability stack, and automated cluster health monitoring—built on Linux (WSL2 Ubuntu) to mirror production HPC/CAD environments.

## Architecture & Tech Stack
* **HPC Scheduling:** Slurm (`slurmctld`, `slurmd`), Munge authentication
* **EDA Workload:** Verilator (Verilog RTL simulation)
* **Observability:** Docker Compose, Prometheus, Grafana, Python (custom mock FlexLM exporter)
* **Automation:** Python, Bash, Cron

<img width="1560" height="717" alt="Screenshot 2026-12-26 183746" src="https://github.com/user-attachments/assets/407d7943-b60c-4f15-89d3-0363da40806c" />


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

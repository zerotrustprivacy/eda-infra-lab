# EDA / CAD Infrastructure Home Lab

![RTL Simulation CI](https://github.com/zerotrustprivacy/eda-infra-lab/actions/workflows/rtl-ci.yml/badge.svg)

A hands-on home lab simulating a semiconductor compute farm, EDA license observability stack, and automated cluster health monitoring—built on Linux (WSL2 Ubuntu) to mirror production HPC/CAD environments.

## Architecture & Tech Stack
* **HPC Scheduling:** Slurm (`slurmctld`, `slurmd`), Munge authentication
* **EDA Workload:** Verilator (Verilog RTL simulation)
* **Environment Management:** Lmod (Lua-based modulefiles for pinned EDA tool versions)
* **CI/CD:** GitHub Actions (automated Verilog linting and simulation on push)
* **Observability:** Docker Compose, Prometheus, Grafana, Python (custom mock FlexLM exporter)
* **Automation:** Python, Bash, Cron

<img width="1560" height="717" alt="Screenshot 2026-12-26 183746" src="https://github.com/user-attachments/assets/407d7943-b60c-4f15-89d3-0363da40806c" />


## Project Structure
```text
eda-lab/
├── .github/workflows/
│   └── rtl-ci.yml            # GitHub Actions pipeline for automated Verilator runs
├── automation/
│   └── slurm_watchdog.py     # Polls sinfo/squeue to detect down/drained nodes
├── modulefiles/
│   ├── verilator/5.0.lua     # Lmod modulefile for Verilator
│   └── vcs/2026.1.lua        # Mock Synopsys VCS modulefile with FlexLM pointer
├── monitoring/
│   ├── docker-compose.yml    # Orchestrates Prometheus, Grafana, and exporter
│   ├── mock_flexlm.py        # Exposes simulated VCS & Xcelium license metrics
│   └── prometheus.yml        # Scrape configuration (5s interval)
├── counter.v                 # Sample Verilog RTL design
├── run_verilator.sh          # Slurm batch script loading Verilator via Lmod
└── test_sim.sh               # Parallel Slurm job array test
```
### Environment Modules & Automated RTL CI/CD
* Configured **Lmod** with custom Lua modulefiles (`verilator/5.0` and mock `vcs/2026.1`) to isolate EDA tool versions and FlexLM license variables cleanly without polluting the global Linux `PATH`.
* Updated `run_verilator.sh` to dynamically load `verilator/5.0` inside Slurm batch jobs.
* Built a **GitHub Actions** workflow (`rtl-ci.yml`) that spins up an Ubuntu runner on every push or pull request to `main`, installs Verilator, and automatically compiles and simulates `counter.v` to catch RTL regressions early.

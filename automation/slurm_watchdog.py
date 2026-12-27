import subprocess
from datetime import datetime

LOG_FILE = "cluster_health.log"

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def check_cluster():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nodes = run_cmd('sinfo -h -o "%n %T"')
    jobs = run_cmd('squeue -h -o "%i %j %T %M"')

    alerts = []
    for line in nodes.splitlines():
        if not line:
            continue
        node_name, state = line.split()
        if any(bad in state.lower() for bad in ["down", "drain", "fail"]):
            alerts.append(f"ALERT: Node {node_name} is in state '{state}'")

    job_count = len(jobs.splitlines()) if jobs else 0
    status = " | ".join(alerts) if alerts else "OK: All nodes healthy"
    entry = f"[{timestamp}] {status} | Active/Queued Jobs: {job_count}\n"

    with open(LOG_FILE, "a") as f:
        f.write(entry)

    print(entry.strip())

if __name__ == "__main__":
    check_cluster()

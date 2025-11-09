import subprocess
import time
import os
import signal
import random

NUM_NODES = 100          # total fog node processes to emulate
BASE_PORT = 10000        # first port (each node increments by 1)
NODE_PATH = "dockerfiles/fognode/app.py"

def start_nodes():
    procs = []
    for i in range(NUM_NODES):
        port = BASE_PORT + i
        node_id = f"node{i}"
        cmd = [
            "python", NODE_PATH,
            "--node-id", node_id,
            "--port", str(port),
            "--workload", "idle",

            "--delay-ms", str(random.randint(5, 150)),   # simulate 5–150 ms
            "--loss-pct", str(random.uniform(0, 3.0))    # 0–3 % packet loss
        ]
        # start each node in background
        p = subprocess.Popen(cmd)
        procs.append(p)
        time.sleep(0.2)  # small stagger to avoid spike
        print(f"Started {node_id} on port {port}")
    return procs

def stop_nodes(procs):
    for p in procs:
        try:
            os.kill(p.pid, signal.SIGTERM)
        except Exception:
            pass

if __name__ == "__main__":
    print(f"Launching {NUM_NODES} fog node simulators...")
    procs = start_nodes()
    input("Press ENTER to stop all fog nodes...\n")
    stop_nodes(procs)
    print("All nodes stopped.")

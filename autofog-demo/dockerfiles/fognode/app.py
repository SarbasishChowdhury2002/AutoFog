'''from prometheus_client import Gauge, start_http_server
import argparse, time, threading, random
from http.server import BaseHTTPRequestHandler, HTTPServer

parser = argparse.ArgumentParser()
parser.add_argument("--node-id", default="node0")
args = parser.parse_args()
NODE_ID = args.node_id

REQ = Gauge('fog_node_requests_total', 'Requests processed', ['node'])
CPU = Gauge('fog_node_cpu_load', 'CPU load', ['node'])
REQ.labels(NODE_ID).set(0)
CPU.labels(NODE_ID).set(0)

start_http_server(8000)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/work"):
            t = random.uniform(0.05, 0.3)
            end = time.time() + t
            while time.time() < end:
                _ = sum(i*i for i in range(1000))
            REQ.labels(NODE_ID).inc()
            CPU.labels(NODE_ID).set(random.uniform(5, 80))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"AutoFog node active")

def server():
    HTTPServer(('0.0.0.0', 8001), Handler).serve_forever()

if __name__ == "__main__":
    threading.Thread(target=server, daemon=True).start()
    while True:
        CPU.labels(NODE_ID).set(random.uniform(5, 50))
        time.sleep(5)
'''





from prometheus_client import Gauge, start_http_server
import argparse, time, threading, random
from http.server import BaseHTTPRequestHandler, HTTPServer

parser = argparse.ArgumentParser()
parser.add_argument("--node-id", default="node0")
parser.add_argument("--port", type=int, default=8000)   # dynamic base port
parser.add_argument("--workload", default="idle")       # 👈 new argument added


parser.add_argument("--delay-ms", type=int, default=10)     # delay injection
parser.add_argument("--loss-pct", type=float, default=0.0)      # packet loss injection


args = parser.parse_args()

NODE_ID = args.node_id
BASE_PORT = args.port
WORKLOAD = args.workload   # store it, can be used for simulation variation


DELAY_S = args.delay_ms / 1000.0    # added for delay
LOSS_PCT = args.loss_pct            # added for packet loss



REQ = Gauge('fog_node_requests_total', 'Requests processed', ['node'])
CPU = Gauge('fog_node_cpu_load', 'CPU load', ['node'])
REQ.labels(NODE_ID).set(0)
CPU.labels(NODE_ID).set(0)


# Added delay/loss as Prometheus metrics
DELAY = Gauge('fog_node_network_delay_ms', 'Simulated network delay (ms)', ['node'])
LOSS = Gauge('fog_node_packet_loss_pct', 'Simulated packet loss (%)', ['node'])
DELAY.labels(NODE_ID).set(args.delay_ms)
LOSS.labels(NODE_ID).set(args.loss_pct)



start_http_server(BASE_PORT)  # expose /metrics here

class Handler(BaseHTTPRequestHandler):
    '''def do_GET(self):
        if self.path.startswith("/work"):
            # Simulate CPU work
            if WORKLOAD == "heavy":
                t = random.uniform(0.2, 0.6)
            elif WORKLOAD == "medium":
                t = random.uniform(0.1, 0.3)
            else:  # idle
                t = random.uniform(0.05, 0.1)

            end = time.time() + t
            while time.time() < end:
                _ = sum(i*i for i in range(1000))

            REQ.labels(NODE_ID).inc()
            CPU.labels(NODE_ID).set(random.uniform(5, 80))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"AutoFog node active")'''
    

    # newly added coded
    def do_GET(self):
        if self.path.startswith("/work"):
            # Simulate packet loss
            if random.random() < (LOSS_PCT / 100.0):
                self.send_response(503)
                self.end_headers()
                self.wfile.write(b"packet dropped (simulated)")
                return

            # Simulate network delay
            time.sleep(DELAY_S + random.uniform(0, 0.02))  # base delay + jitter

            # Simulate CPU work
            t = random.uniform(0.05, 0.3)
            end = time.time() + t
            while time.time() < end:
                _ = sum(i*i for i in range(1000))

            REQ.labels(NODE_ID).inc()
            CPU.labels(NODE_ID).set(random.uniform(5, 80))

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")

        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"AutoFog node active")





def server():
    HTTPServer(('0.0.0.0', BASE_PORT + 1), Handler).serve_forever()

if __name__ == "__main__":
    print(f"[{NODE_ID}] metrics:{BASE_PORT}  workload:{BASE_PORT+1} (mode={WORKLOAD})")
    threading.Thread(target=server, daemon=True).start()
    while True:
        # Background CPU fluctuation to simulate load
        if WORKLOAD == "heavy":
            CPU.labels(NODE_ID).set(random.uniform(50, 90))
        elif WORKLOAD == "medium":
            CPU.labels(NODE_ID).set(random.uniform(20, 70))
        else:
            CPU.labels(NODE_ID).set(random.uniform(5, 50))
        time.sleep(5)

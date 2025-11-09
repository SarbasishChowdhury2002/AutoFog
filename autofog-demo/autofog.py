#!/usr/bin/env python3
import argparse, os, subprocess

TEMPLATE_FILE = "docker-compose.template.yml"
PROM_FILE = "prometheus/prometheus.yml"

def generate_compose(num_nodes, base_name="node"):
    node_blocks = []
    prom_targets = []

    for i in range(1, num_nodes + 1):
        name = f"{base_name}{i}"
        node_block = f"""
  {name}:
    build:
      context: ./dockerfiles/fognode
      dockerfile: Dockerfile
    cap_add:
      - NET_ADMIN
    environment:
      - FOG_NODE_ID={name}
      - FOG_DELAY_MS={10 * i}
      - FOG_BW_KBIT={2000 + i * 500}
    ports:
      - "8000"     # random host port for metrics
      - "8001"     # random host port for app
    networks:
      - autofog-net
"""
        node_blocks.append(node_block)
        prom_targets.append(f"\"{name}:8000\"")

    nodes_text = "\n".join(node_blocks)

    with open(TEMPLATE_FILE) as f:
        tpl = f.read()

    composed = tpl.replace("{NODE_SERVICES}", nodes_text)
    composed += """
networks:
  autofog-net:
    driver: bridge
"""
    with open("docker-compose.yml", "w") as f:
        f.write(composed)

    with open(PROM_FILE) as f:
        prom_tpl = f.read()

    prom_out = prom_tpl.replace("{NODE_TARGETS}", "[" + ",".join(prom_targets) + "]")
    with open(PROM_FILE, "w") as f:
        f.write(prom_out)

    print(f"✅ Generated docker-compose.yml for {num_nodes} fog nodes")

def build_and_up():
    # Detect correct docker compose command
    compose_cmd = "docker compose" if subprocess.call("docker compose version",
                    shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0 else "docker-compose"
    print("🚀 Building and starting containers...")
    subprocess.check_call(f"{compose_cmd} build --pull", shell=True)
    subprocess.check_call(f"{compose_cmd} up -d", shell=True)
    print("✅ AutoFog started successfully!\n")
    print("Prometheus → http://localhost:9090")
    print("Grafana    → http://localhost:3000 (admin / admin)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=3, help="Number of fog nodes")
    parser.add_argument("--run", action="store_true", help="Build and run after generation")
    args = parser.parse_args()

    generate_compose(args.nodes)
    if args.run:
        build_and_up()


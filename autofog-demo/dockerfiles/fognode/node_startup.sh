#!/usr/bin/env bash
set -e

DELAY_MS=${FOG_DELAY_MS:-10}
BW=${FOG_BW_KBIT:-10000}

tc qdisc del dev eth0 root 2>/dev/null || true
tc qdisc add dev eth0 root handle 1: htb default 11
tc class add dev eth0 parent 1: classid 1:1 htb rate ${BW}kbit
tc class add dev eth0 parent 1:1 classid 1:11 htb rate ${BW}kbit
tc qdisc add dev eth0 parent 1:11 netem delay ${DELAY_MS}ms

python3 /app/app.py --node-id "${FOG_NODE_ID:-node0}"


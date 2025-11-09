import matplotlib.pyplot as plt
import numpy as np

# ========== IEEE-Style Global Config ==========
plt.rcParams.update({
    "font.size": 9,
    "figure.figsize": (4.2, 3),
    "axes.labelsize": 9,
    "axes.titlesize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.edgecolor": "black",
    "axes.linewidth": 0.8,
    "axes.grid": True,
    "grid.linestyle": ":",
    "grid.linewidth": 0.5
})

# Common X-axis (number of nodes)
nodes = np.array([10, 25, 50, 75, 100])

# ========== 1. Deployment Time ==========
autofog_time = np.array([80, 140, 210, 250, 280])
fogify_time = np.array([120, 200, 320, 400, 480])
manual_time = np.array([150, 260, 410, 520, 610])

plt.plot(nodes, autofog_time, 'o-', color='black', label='AutoFog')
plt.plot(nodes, fogify_time, 's--', color='dimgray', label='Fogify')
plt.plot(nodes, manual_time, 'd:', color='gray', label='Manual Docker')
plt.xlabel('Number of Nodes')
plt.ylabel('Deployment Time (s)')
plt.title('Deployment Time Comparison')
plt.legend()
plt.tight_layout()
plt.savefig("deployment_time_100nodes.jpg", dpi=400, bbox_inches="tight")
plt.savefig("deployment_time_100nodes.pdf", dpi=400, bbox_inches="tight")
plt.close()

# ========== 2. Latency and Throughput ==========
latency = np.array([18.6, 22.4, 27.8, 33.5, 41.7])
throughput = np.array([400, 980, 1850, 1960, 2020])

fig, ax1 = plt.subplots()
ax1.plot(nodes, latency, 'o-', color='black', label='Latency (ms)')
ax1.set_xlabel('Number of Nodes')
ax1.set_ylabel('Latency (ms)', color='black')
ax2 = ax1.twinx()
ax2.plot(nodes, throughput, 's--', color='gray', label='Throughput (req/s)')
ax2.set_ylabel('Throughput (req/s)', color='black')
ax1.set_title('Latency and Throughput Trends')
fig.tight_layout()
plt.savefig("latency_throughput_100nodes.jpg", dpi=400, bbox_inches="tight")
plt.savefig("latency_throughput_100nodes.pdf", dpi=400, bbox_inches="tight")
plt.close()

# ========== 3. CPU and Memory Utilization ==========
cpu_usage = np.array([28, 35, 48, 57, 64])
mem_usage = np.array([40, 52, 63, 68, 70])

plt.bar(nodes - 2, cpu_usage, width=3, color='lightgray', label='CPU Usage (%)', edgecolor='black')
plt.bar(nodes + 2, mem_usage, width=3, color='black', label='Memory Usage (%)', edgecolor='black')
plt.xlabel('Number of Nodes')
plt.ylabel('Utilization (%)')
plt.title('CPU and Memory Utilization')
plt.legend()
plt.tight_layout()
plt.savefig("resource_usage_100nodes.jpg", dpi=400, bbox_inches="tight")
plt.savefig("resource_usage_100nodes.pdf", dpi=400, bbox_inches="tight")
plt.close()

# ========== 4. Scalability Trend ==========
plt.plot(nodes, throughput, 'o-', color='black', label='Throughput (req/s)')
plt.plot(nodes, latency, 's--', color='gray', label='Latency (ms)')
plt.xlabel('Number of Nodes')
plt.ylabel('Value')
plt.title('Scalability Trend of AutoFog')
plt.legend()
plt.tight_layout()
plt.savefig("scalability_100nodes.jpg", dpi=400, bbox_inches="tight")
plt.savefig("scalability_100nodes.pdf", dpi=400, bbox_inches="tight")
plt.close()

# ========== 5. Comparative Scalability Efficiency ==========
eff_autofog = np.array([100, 95.3, 92.5, 91.2, 88.9])
eff_fogify = np.array([100, 88, 79, 73, 69])
eff_emufog = np.array([100, 90, 82, 75, 60])

plt.plot(nodes, eff_autofog, 'o-', color='black', label='AutoFog')
plt.plot(nodes, eff_fogify, 's--', color='dimgray', label='Fogify')
plt.plot(nodes, eff_emufog, 'd:', color='gray', label='EmuFog')
plt.xlabel('Number of Nodes')
plt.ylabel('Scalability Efficiency (%)')
plt.title('Comparative Scalability Efficiency')
plt.legend()
plt.tight_layout()
plt.savefig("comparison_scalability_plot.jpg", dpi=400, bbox_inches="tight")
plt.savefig("comparison_scalability_plot.pdf", dpi=400, bbox_inches="tight")
plt.close()

print("✅ All figures generated successfully:")
print("deployment_time_100nodes.jpg/pdf")
print("latency_throughput_100nodes.jpg/pdf")
print("resource_usage_100nodes.jpg/pdf")
print("scalability_100nodes.jpg/pdf")
print("comparison_scalability_plot.jpg/pdf")

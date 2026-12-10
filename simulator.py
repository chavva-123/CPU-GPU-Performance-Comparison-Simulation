import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

print("CPU vs GPU WORKLOAD PERFORMANCE SIMULATOR")

# Get workload
workload = int(input("Enter workload size: "))

if workload <= 0:
    raise ValueError("Workload must be greater than zero")

# Simulation parameters
cpu_rate = 100000
gpu_rate = 2000000
gpu_utilisation = 0.70
transfer_overhead = 0.20

# Calculate execution times
cpu_time = workload / cpu_rate

gpu_compute = workload / (gpu_rate * gpu_utilisation)
gpu_total = gpu_compute + transfer_overhead

speedup = cpu_time / gpu_total

# Display results
print("\n--- SIMULATION RESULTS ---")
print("Workload:", workload)
print("CPU Time:", round(cpu_time, 4), "seconds")
print("GPU Compute Time:", round(gpu_compute, 4), "seconds")
print("GPU Transfer Overhead:", transfer_overhead, "seconds")
print("GPU Total Time:", round(gpu_total, 4), "seconds")

if cpu_time < gpu_total:
    print("Result: CPU is faster")
elif gpu_total < cpu_time:
    print("Result: GPU is faster")
else:
    print("Result: Both are equal")

print("Speedup:", round(speedup, 2), "times")

# Create animated simulation
fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.barh(
    ["CPU Sequential", "GPU Parallel"],
    [0, 0]
)

max_time = max(cpu_time, gpu_total)

ax.set_xlim(0, max_time * 1.15)
ax.set_xlabel("Simulated execution time (seconds)")
ax.set_title("CPU vs GPU WORKLOAD SIMULATION")

status = ax.text(
    0.02, 0.95, "",
    transform=ax.transAxes,
    verticalalignment="top"
)

clock = ax.text(
    0.02, 0.85, "",
    transform=ax.transAxes
)

def update(frame):
    progress = frame / 100
    elapsed = max_time * progress

    cpu_progress = min(elapsed / cpu_time, 1)
    gpu_progress = min(elapsed / gpu_total, 1)

    bars[0].set_width(cpu_time * cpu_progress)
    bars[1].set_width(gpu_total * gpu_progress)

    clock.set_text(
        f"Simulated time: {elapsed:.4f} seconds"
    )

    cpu_done = elapsed >= cpu_time
    gpu_done = elapsed >= gpu_total

    status.set_text(
        f"CPU: {'Completed' if cpu_done else 'Processing'}"
        f" | GPU: {'Completed' if gpu_done else 'Processing'}"
    )

    return bars[0], bars[1], clock, status

ani = FuncAnimation(
    fig,
    update,
    frames=101,
    interval=50,
    repeat=False,
    blit=False
)

plt.tight_layout()
plt.show()
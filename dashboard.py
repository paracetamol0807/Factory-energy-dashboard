import matplotlib.pyplot as plt
import matplotlib.animation as animation
import csv

readings = []

def update(frame):
    try:
        with open("energy_log.csv") as f:
            rows = list(csv.DictReader(f))
            readings.clear()
            readings.extend([float(r["power_w"]) for r in rows[-50:]])  # last 50 points
    except: pass
    plt.cla()
    plt.plot(readings, color="orange")
    plt.axhline(500, color="red", linestyle="--", label="Threshold (500W)")
    plt.title("Factory Energy Usage — Live")
    plt.xlabel("Time (readings)")
    plt.ylabel("Power (W)")
    plt.legend()
    plt.tight_layout()

fig = plt.figure()
ani = animation.FuncAnimation(fig, update, interval=2000)
plt.show()
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
from scipy import integrate, interpolate, optimize, stats

data = pd.read_csv(
    '/Users/wlaw/Rocketry/AeroTech_F52C.eng',
    sep=r"\s+",
    comment=";",
    skiprows=2,
    names=["Time (s)", "Thrust (N)"],
    header=None,
    usecols=[0, 1],
    dtype=float
)

data1 = pd.read_csv(
    '/Users/wlaw/Rocketry/AeroTech_F67W.eng',
    sep = r"\s+",
    comment = ";",
    skiprows = 1,
    names=["Time (s)", "Thrust (N)"],
    header=None,
    usecols=[0,1],
    dtype=float
)

data2 = pd.read_csv(
    '/Users/wlaw/Rocketry/AeroTech_F27R_L.eng',
    sep = r"\s+",
    comment = ";",
    skiprows = 4,
    names=["Time (s)", "Thrust (N)"],
    header=None,
    usecols=[0,1],
    dtype=float
)
data3 = pd.read_csv(
    '/Users/wlaw/Rocketry/TSP_F35.eng',
    sep = r"\s+",
    comment = ";",
    skiprows = 3,
    names=["Time (s)", "Thrust (N)"],
    header=None,
    usecols=[0,1],
    dtype=float
)

fig, ax = plt.subplots(figsize=(8,5))

a = integrate.trapezoid(data["Thrust (N)"], x=data["Time (s)"])
b = integrate.trapezoid(data1["Thrust (N)"], x=data1["Time (s)"])
c = integrate.trapezoid(data2["Thrust (N)"], x=data2["Time (s)"])
d = integrate.trapezoid(data3["Thrust (N)"], x=data3["Time (s)"])

plt.figure(1)
ax.plot(data["Time (s)"],data["Thrust (N)"],color="blue",linewidth=2)
ax.plot(data1["Time (s)"],data1["Thrust (N)"],color="orange",linewidth=2)
ax.plot(data2["Time (s)"],data2["Thrust (N)"],color="green",linewidth=2)
ax.plot(data3["Time (s)"],data3["Thrust (N)"],color="red",linewidth=2)
ax.legend(["F52C","F67W","F27R_L","F35"],loc="upper right",fontsize=10)

ax.set_title("Thrust Curves of F Motors", fontsize = 14,fontweight = 'bold')
ax.set_xlabel("Time (s)",)
ax.set_ylabel("Thrust (N)")
ax.grid(True,linestyle=":",alpha=0.8)

plt.figure(2)
plt.plot([a, b, c, d], marker='o')
plt.xlabel("Motor")
plt.ylabel("Impulse (N·s)")
plt.title("Impulse Comparison of F Motors")
plt.xticks([0, 1, 2, 3], ["F52C", "F67W", "F27R_L", "F35"])

plt.figure(3)
peak_thrusts = [data["Thrust (N)"].max(), data1["Thrust (N)"].max(), data2["Thrust (N)"].max(), data3["Thrust (N)"].max()]
plt.bar(["F52C", "F67W", "F27R_L", "F35"], peak_thrusts, color=["blue", "orange", "green", "red"])
plt.xlabel("Motor")
plt.ylabel("Peak Thrust (N)")
plt.title("Peak Thrust Comparison of F Motors")
plt.tight_layout()
plt.show()
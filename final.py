import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
data = pd.read_csv('/Users/wlaw/Downloads/AeroTech_F52C.eng',
                   sep=r"\s+", comment=";")
fig, ax = plt.subplots(figsize=(8,5))
ax.plot(data["Time (s)"],data["Thrust (N)"],color="blue",linewidth=2)

ax.set_title("Thrust Curves of F Motors", fontsize = 14,fontweight = 'bold')
ax.set_xlabel("Time (s)",)
ax.set_ylabel("Thrust (N)")
ax.grid(True,linestyle=":",alpha=0.8)

plt.tight_layout()
plt.show()
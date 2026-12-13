import numpy as np
def plot_workspace(filename="workspace.png", n=20_000, l1=0.5, l2=0.4):
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)  # fixed seed: same picture every run
t1 = rng.uniform(-np.pi, np.pi, n)
t2 = rng.uniform(0.0, np.radians(150), n)
x = l1 * np.cos(t1) + l2 * np.cos(t1 + t2)
y = l1 * np.sin(t1) + l2 * np.sin(t1 + t2)

fig, ax = plt.subplots(figsize=(5, 5))
ax.scatter(x, y, s=1, label="hand positions")
a = np.linspace(0, 2 * np.pi, 400)
for radius, colour in ((0.252, "red"), (0.9, "black")):
    ax.plot(radius * np.cos(a), radius * np.sin(a), colour,
            label=f"r = {radius} m")
ax.set_aspect("equal")
ax.set_xlabel("x in base frame (m)")
ax.set_ylabel("y in base frame (m)")
ax.legend(loc="upper right", fontsize=7)
fig.savefig(filename, dpi=200, bbox_inches="tight")
plt.close(fig)
d = np.hypot(x, y)
return d.min(), d.max()

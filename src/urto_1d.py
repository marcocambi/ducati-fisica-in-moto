import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.2, 5.0, 200)  # m2 / m1
v1_i, v2_i = 4.0, -2.0

v1_f = ((1 - r) * v1_i + 2 * r * v2_i) / (1 + r)
v2_f = ((r - 1) * v2_i + 2 * v1_i) / (1 + r)

plt.plot(r, v1_f, label="v1_f")
plt.plot(r, v2_f, label="v2_f")
plt.axhline(0, linestyle="--", linewidth=0.8)
plt.xlabel("m2 / m1")
plt.ylabel("Velocita finale (m/s)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("assets/urto_1d.png", dpi=200)

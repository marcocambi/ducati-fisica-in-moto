import numpy as np
import matplotlib.pyplot as plt

g = 9.81
r = np.linspace(15, 150, 200)
for mu in (0.9, 0.4):
    v_max = np.sqrt(mu * r * g)
    plt.plot(r, v_max, label=f"v_max (mu={mu})")

plt.xlabel("Raggio r (m)")
plt.ylabel("Velocita limite (m/s)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("assets/curva_limite.png", dpi=200)

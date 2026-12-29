import numpy as np
import matplotlib.pyplot as plt

g = 9.81
r = np.linspace(15, 150, 200)

plt.figure(figsize=(7, 4.5))
for mu, nome in [(0.9, "Asciutto (mu=0.9)"), (0.4, "Bagnato (mu=0.4)")]:
    v_max = np.sqrt(mu * r * g)
    plt.plot(r, v_max, label=nome)

plt.title("Velocita limite in curva al variare del raggio")
plt.xlabel("Raggio r (m)")
plt.ylabel("Velocita massima v_max (m/s)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("assets/curva_limite.png", dpi=200)

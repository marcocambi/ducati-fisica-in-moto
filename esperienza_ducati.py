from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ASSETS = Path("assets")
ASSETS.mkdir(parents=True, exist_ok=True)


def urto_elastico_1d(m1: float, m2: float, v1_i: float, v2_i: float):
    v1_f = ((m1 - m2) * v1_i + 2 * m2 * v2_i) / (m1 + m2)
    v2_f = ((m2 - m1) * v2_i + 2 * m1 * v1_i) / (m1 + m2)
    return v1_f, v2_f


def salva_urto_1d():
    # Sweep del rapporto m2/m1 (confronto con lancio parallelo: v1_i = 6 m/s, v2_i = 2 m/s)
    m1 = 1.0
    v1_i, v2_i = 6.0, 2.0
    rapporti = np.linspace(0.2, 5.0, 200)
    v1_f, v2_f = urto_elastico_1d(m1, rapporti * m1, v1_i, v2_i)

    plt.figure(figsize=(8, 4.5), dpi=160)
    plt.plot(rapporti, v1_f, label="v1_f (massa leggera)", linewidth=2)
    plt.plot(rapporti, v2_f, label="v2_f (massa pesante)", linewidth=2)
    plt.axhline(0, linestyle="--", linewidth=1, alpha=0.7)
    plt.title("Urto elastico 1D: velocità finali al variare di m2/m1")
    plt.xlabel("m2 / m1")
    plt.ylabel("Velocità finale (m/s)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(ASSETS / "urto_1d.png")
    plt.close()


def salva_curva_limite():
    raggi = np.linspace(15, 150, 200)
    g = 9.81
    mu_asciutto = 0.9
    mu_bagnato = 0.4

    v_asciutto = np.sqrt(mu_asciutto * raggi * g)
    v_bagnato = np.sqrt(mu_bagnato * raggi * g)

    plt.figure(figsize=(8, 4.5), dpi=160)
    plt.plot(raggi, v_asciutto, label="Asciutto (mu = 0.9)", linewidth=2)
    plt.plot(raggi, v_bagnato, label="Bagnato (mu = 0.4)", linewidth=2)
    plt.title("Velocità limite in curva al variare del raggio")
    plt.xlabel("Raggio r (m)")
    plt.ylabel("Velocità massima v_max (m/s)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(ASSETS / "curva_limite.png")
    plt.close()


if __name__ == "__main__":
    salva_urto_1d()
    salva_curva_limite()

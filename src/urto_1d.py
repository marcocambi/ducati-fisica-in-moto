import numpy as np
import matplotlib.pyplot as plt

def urto_elastico_1d(m1, m2, v1_i, v2_i):
    v1_f = ((m1 - m2) * v1_i + 2 * m2 * v2_i) / (m1 + m2)
    v2_f = ((m2 - m1) * v2_i + 2 * m1 * v1_i) / (m1 + m2)
    return v1_f, v2_f

def main():
    # Caso 1: m2 > m1 (4x) con lancio parallelo (v1_i > v2_i > 0)
    m1_a, m2_a = 1.0, 4.0
    v1_i_a, v2_i_a = 6.0, 2.0
    v1_f_a, v2_f_a = urto_elastico_1d(m1_a, m2_a, v1_i_a, v2_i_a)

    # Caso 2: m2 >> m1 (10x) con lancio parallelo
    m1_b, m2_b = 1.0, 10.0
    v1_i_b, v2_i_b = 6.0, 1.0
    v1_f_b, v2_f_b = urto_elastico_1d(m1_b, m2_b, v1_i_b, v2_i_b)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), dpi=160)
    fig.patch.set_facecolor("#FFFFFF")

    casi = [
        (ax1, "Caso 1: m2 > m1 (4x) — Lancio parallelo", m1_a, m2_a, v1_i_a, v2_i_a, v1_f_a, v2_f_a),
        (ax2, "Caso 2: m2 >> m1 (10x) — Lancio parallelo", m1_b, m2_b, v1_i_b, v2_i_b, v1_f_b, v2_f_b),
    ]

    for ax, title, m1, m2, v1i, v2i, v1f, v2f in casi:
        labels = ["m1 (leggera)", "m2 (pesante)"]
        x = np.arange(len(labels))
        w = 0.34

        ax.bar(x - w/2, [v1i, v2i], width=w, label="Prima dell'urto", color="#94A3B8")
        ax.bar(x + w/2, [v1f, v2f], width=w, label="Dopo l'urto", color=["#2563EB", "#EA580C"])

        ax.axhline(0, color="#475569", linewidth=1, linestyle="--")
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=10)
        ax.set_ylabel("Velocità (m/s)", fontsize=10)
        ax.set_title(title, fontsize=11, fontweight="bold", pad=10)
        ax.grid(axis="y", linestyle=":", alpha=0.6)
        ax.set_ylim(-6.5, 8.5)
        ax.legend(loc="upper right", fontsize=8.5, frameon=True)

        delta_v1 = v1f - v1i
        ax.annotate(
            f"Δv1 = {delta_v1:.1f} m/s",
            xy=(0 + w/2, v1f),
            xytext=(0.18, v1f - 1.5 if v1f > -3 else v1f + 1.5),
            arrowprops=dict(arrowstyle="->", color="#1E3A8A", lw=1.2),
            fontsize=8.5,
            fontweight="bold",
            color="#1E3A8A",
        )

    plt.tight_layout()
    plt.savefig("assets/urto_1d_casi.png", dpi=180)
    plt.close()

if __name__ == "__main__":
    main()

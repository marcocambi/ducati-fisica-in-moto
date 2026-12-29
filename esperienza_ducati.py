from __future__ import annotations

from pathlib import Path
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

G = 9.81


def configure_style() -> None:
    plt.rcParams.update(
        {
            "font.sans-serif": "DejaVu Sans",
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 0.9,
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.0,
            "grid.color": "#CBD5E1",
            "grid.linestyle": ":",
            "grid.alpha": 0.65,
        }
    )


def save_fig(fig: plt.Figure, out_path: Path) -> None:
    fig.tight_layout()
    fig.savefig(out_path, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


# ---------------------------------------------------------------------------
# ESPERIMENTO 1: Il tavolo e le due masse (cubo legno m1 vs cubo metallo m2)
# ---------------------------------------------------------------------------

def img_01_spinta_uguale_e_proporzionale(out_dir: Path) -> None:
    m_legno, m_metallo = 0.25, 1.50
    f_uguale = 3.0
    a_legno = f_uguale / m_legno
    a_metallo = f_uguale / m_metallo

    mu_piano = 0.22
    v0 = 3.0
    t_legno = (v0 / (mu_piano * G)) * 0.72
    t_metallo = v0 / (mu_piano * G)
    s_legno = 0.5 * v0 * t_legno
    s_metallo = 0.5 * v0 * t_metallo

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.2, 4.3))

    bars1 = ax1.bar(["Legno", "Metallo"], [a_legno, a_metallo], color=["#D97706", "#334155"], width=0.52)
    ax1.set_title("Stessa forza: a = F/m")
    ax1.set_ylabel("Accelerazione (m/s²)")
    ax1.grid(axis="y")
    for b, v in zip(bars1, [a_legno, a_metallo]):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.25, f"{v:.1f}", ha="center", fontweight="bold")

    bars2 = ax2.bar(["Legno", "Metallo"], [t_legno, t_metallo], color=["#D97706", "#334155"], width=0.52)
    ax2.set_title("Stessa v0: tempo di arresto")
    ax2.set_ylabel("Tempo (s)")
    ax2.grid(axis="y")
    for b, v in zip(bars2, [t_legno, t_metallo]):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.03, f"{v:.2f} s", ha="center", fontweight="bold")

    bars3 = ax3.bar(["Legno", "Metallo"], [s_legno, s_metallo], color=["#D97706", "#334155"], width=0.52)
    ax3.set_title("Stessa v0: spazio di arresto")
    ax3.set_ylabel("Spazio indicativo (m)")
    ax3.grid(axis="y")
    for b, v in zip(bars3, [s_legno, s_metallo]):
        ax3.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{v:.2f} m", ha="center", fontweight="bold")

    save_fig(fig, out_dir / "cubi_spinta_arresto.png")


def img_02_urti_frontale_e_obliquo(out_dir: Path) -> None:
    """Schema/confronto urto frontale (1D) e urto obliquo (2D) tra cubo legno e cubo metallo."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.4))

    # Frontale 1D
    m1, m2 = 0.25, 1.50
    v1i, v2i = 4.0, -1.0
    v1f = ((m1 - m2) * v1i + 2 * m2 * v2i) / (m1 + m2)
    v2f = ((m2 - m1) * v2i + 2 * m1 * v1i) / (m1 + m2)
    # Smorzamento realistico per attrito/non perfetta elasticità
    e_lab = 0.72
    v1f_lab = v1f * e_lab
    v2f_lab = v2f * e_lab

    x = np.arange(2)
    w = 0.34
    ax1.bar(x - w / 2, [v1i, v2i], width=w, label="Prima", color="#94A3B8")
    ax1.bar(x + w / 2, [v1f_lab, v2f_lab], width=w, label="Dopo (con perdite)", color=["#D97706", "#334155"])
    ax1.axhline(0, color="#475569", linestyle="--", lw=1.0)
    ax1.set_xticks(x)
    ax1.set_xticklabels(["Legno (m1)", "Metallo (m2)"])
    ax1.set_ylabel("Velocità (m/s)")
    ax1.set_title("Urto frontale: rimbalzo netto di m1")
    ax1.grid(axis="y")
    ax1.legend(fontsize=8.5)

    # Obliquo 2D (vettori velocità prima/dopo)
    ax2.quiver(0, 0, 3.6, 0.0, angles="xy", scale_units="xy", scale=1, color="#D97706", label="Legno v_i")
    ax2.quiver(0, 0, 1.8, 2.4, angles="xy", scale_units="xy", scale=1, color="#F59E0B", linestyle="--", label="Legno v_f (deviato)")
    ax2.quiver(0, 0, 1.2, -0.4, angles="xy", scale_units="xy", scale=1, color="#334155", label="Metallo v_f (poco deviato)")
    ax2.set_xlim(-0.5, 4.5)
    ax2.set_ylim(-2.2, 3.5)
    ax2.set_aspect("equal")
    ax2.set_xlabel("x (m/s)")
    ax2.set_ylabel("y (m/s)")
    ax2.set_title("Urto obliquo (2D): deviazione angolare")
    ax2.grid(True)
    ax2.legend(loc="lower right", fontsize=8.0)

    save_fig(fig, out_dir / "urti_frontale_obliquo.png")


def img_03_schema_cubi_mano(out_dir: Path) -> None:
    """Schema pulito del tavolo con due cubi (legno e metallo) e spinta manuale."""
    fig, ax = plt.subplots(figsize=(10.2, 4.0))
    ax.set_facecolor("#FFFFFF")

    piano = patches.FancyBboxPatch(
        (1.0, 1.15), 8.0, 1.5,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#F8FAFC", edgecolor="#64748B", lw=1.8,
    )
    ax.add_patch(piano)

    # Cubo legno (m1)
    ax.add_patch(patches.Rectangle((2.2, 1.65), 0.75, 0.75, facecolor="#F59E0B", edgecolor="#92400E", lw=1.6))
    ax.text(2.575, 2.025, "m1\nlegno", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1E293B")
    ax.annotate("", xy=(4.4, 2.025), xytext=(3.05, 2.025), arrowprops={"arrowstyle": "->", "color": "#B45309", "lw": 2.4})
    ax.text(3.7, 2.34, "spinta mano", ha="center", fontsize=8.5, color="#92400E", fontweight="bold")

    # Cubo metallo (m2)
    ax.add_patch(patches.Rectangle((6.2, 1.55), 1.0, 1.0, facecolor="#475569", edgecolor="#0F172A", lw=1.6))
    ax.text(6.7, 2.05, "m2\nmetallo", ha="center", va="center", fontsize=8.5, fontweight="bold", color="white")
    ax.annotate("", xy=(8.1, 2.05), xytext=(7.3, 2.05), arrowprops={"arrowstyle": "->", "color": "#0F172A", "lw": 1.6})
    ax.text(7.7, 2.36, "più inerzia", ha="center", fontsize=8.5, color="#0F172A", fontweight="bold")

    ax.text(5.0, 3.35, "Piano normale con attrito: due cubi liberi (nessun filo o collegamento)", ha="center", fontsize=10.5, fontweight="bold")
    ax.set_xlim(0, 10)
    ax.set_ylim(0.5, 3.8)
    ax.axis("off")

    save_fig(fig, out_dir / "schema_cubi_tavolo.png")


# ---------------------------------------------------------------------------
# ESPERIMENTO 2: La motocicletta in curva (controsterzo + dinamica curva)
# ---------------------------------------------------------------------------

def img_04_schema_controsterzo_reale(out_dir: Path) -> None:
    """Schema intuitivo del controsterzo sulla moto vera: sterzo a sinistra -> inclinazione a destra."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))

    for ax, titolo, sterzo_dx, piega_dx in [
        (ax1, "Manubrio a sinistra -> piega a destra", -1, 1),
        (ax2, "Manubrio a destra -> piega a sinistra", 1, -1),
    ]:
        ax.set_facecolor("#FFFFFF")
        ax.axvline(0, color="#CBD5E1", linestyle="--", lw=1.0)
        # Sagoma semplificata moto/pilota inclinata
        angle = np.deg2rad(24 * piega_dx)
        x_top, y_top = np.sin(angle) * 2.1, np.cos(angle) * 2.1
        ax.plot([0, x_top], [0, y_top], color="#DC2626", lw=6, solid_capstyle="round")
        ax.add_patch(patches.Circle((x_top, y_top + 0.25), 0.26, facecolor="#0F172A"))
        ax.annotate(
            "Sterzo",
            xy=(sterzo_dx * 0.65, 1.35),
            xytext=(sterzo_dx * 1.45, 1.85),
            arrowprops={"arrowstyle": "->", "color": "#2563EB", "lw": 2.0},
            ha="center", fontsize=9, fontweight="bold", color="#1E3A8A",
        )
        ax.annotate(
            "Piega",
            xy=(piega_dx * 1.15, 0.9),
            xytext=(piega_dx * 1.85, 0.35),
            arrowprops={"arrowstyle": "->", "color": "#EA580C", "lw": 2.0},
            ha="center", fontsize=9, fontweight="bold", color="#9A3412",
        )
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-0.3, 2.9)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(titolo)

    save_fig(fig, out_dir / "controsterzo_moto.png")


def img_05_curva_forza_e_piega(out_dir: Path) -> None:
    """Confronto accelerazione centripeta e angolo di piega al variare della velocità."""
    v = np.linspace(5, 38, 200)
    r = 45.0
    ac = (v**2) / r
    theta = np.rad2deg(np.arctan((v**2) / (r * G)))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.3))
    ax1.plot(v, ac, color="#DC2626", lw=2.3)
    ax1.set_title(f"Accelerazione centripeta (r = {r:.0f} m)")
    ax1.set_xlabel("Velocità v (m/s)")
    ax1.set_ylabel("a_c = v² / r (m/s²)")
    ax1.grid(True)

    ax2.plot(v, theta, color="#2563EB", lw=2.3)
    ax2.set_title(f"Angolo di piega ideale (r = {r:.0f} m)")
    ax2.set_xlabel("Velocità v (m/s)")
    ax2.set_ylabel("Angolo θ (gradi)")
    ax2.grid(True)

    save_fig(fig, out_dir / "curva_centripeta_piega.png")


def img_06_limite_aderenza_raggio(out_dir: Path) -> None:
    """Estensione: limite di aderenza v_max = sqrt(mu_s * r * g) asciutto vs bagnato."""
    r = np.linspace(15, 150, 220)
    v_dry = np.sqrt(0.9 * r * G)
    v_wet = np.sqrt(0.4 * r * G)

    fig, ax = plt.subplots(figsize=(8.8, 4.5))
    ax.plot(r, v_dry, label="Asciutto (μs ≈ 0.9)", color="#2563EB", lw=2.4)
    ax.plot(r, v_wet, label="Bagnato (μs ≈ 0.4)", color="#EA580C", lw=2.4)
    ax.set_title("Estensione: velocità limite in curva al variare del raggio")
    ax.set_xlabel("Raggio di curva r (m)")
    ax.set_ylabel("Velocità massima v_max (m/s)")
    ax.grid(True)
    ax.legend()

    save_fig(fig, out_dir / "curva_limite_aderenza.png")


def main(out_dir: Path = Path("assets")) -> None:
    configure_style()
    out_dir.mkdir(parents=True, exist_ok=True)
    img_03_schema_cubi_mano(out_dir)
    img_01_spinta_uguale_e_proporzionale(out_dir)
    img_02_urti_frontale_e_obliquo(out_dir)
    img_04_schema_controsterzo_reale(out_dir)
    img_05_curva_forza_e_piega(out_dir)
    img_06_limite_aderenza_raggio(out_dir)
    print("Generate 6 immagini in", out_dir)


if __name__ == "__main__":
    main()

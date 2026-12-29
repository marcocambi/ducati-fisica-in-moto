from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

G = 9.81


@dataclass(frozen=True)
class CollisionCase:
    name: str
    m1: float
    m2: float
    v1_i: float
    v2_i: float


@dataclass(frozen=True)
class CurveCase:
    name: str
    mu_s: float
    color: str


def elastic_collision_1d(m1: float, m2: float, v1_i: float, v2_i: float) -> tuple[float, float]:
    denom = m1 + m2
    v1_f = ((m1 - m2) * v1_i + 2.0 * m2 * v2_i) / denom
    v2_f = ((m2 - m1) * v2_i + 2.0 * m1 * v1_i) / denom
    return v1_f, v2_f


def inelastic_collision_1d(m1: float, m2: float, v1_i: float, v2_i: float) -> float:
    return (m1 * v1_i + m2 * v2_i) / (m1 + m2)


def elastic_collision_1d_ratio(
    ratios: np.ndarray,
    m1: float,
    v1_i: float,
    v2_i: float,
) -> tuple[np.ndarray, np.ndarray]:
    m2 = ratios * m1
    denom = m1 + m2
    v1_f = ((m1 - m2) * v1_i + 2.0 * m2 * v2_i) / denom
    v2_f = ((m2 - m1) * v2_i + 2.0 * m1 * v2_i) / denom
    return v1_f, v2_f


def kinetic_energy(m: float, v: float | np.ndarray) -> float | np.ndarray:
    return 0.5 * m * (v**2)


def momentum_1d(m: float, v: float | np.ndarray) -> float | np.ndarray:
    return m * v


def max_corner_speed(mu_s: float, radii: np.ndarray, g: float = G) -> np.ndarray:
    return np.sqrt(mu_s * radii * g)


def ideal_lean_angle_deg(speeds: np.ndarray, radius: float, g: float = G) -> np.ndarray:
    return np.rad2deg(np.arctan((speeds**2) / (radius * g)))


def centripetal_accel(speeds: np.ndarray, radius: float) -> np.ndarray:
    return (speeds**2) / radius


def configure_style() -> None:
    plt.rcParams.update(
        {
            "font.sans-serif": "DejaVu Sans",
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 0.9,
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.0,
            "xtick.labelsize": 9.2,
            "ytick.labelsize": 9.2,
            "grid.color": "#CBD5E1",
            "grid.linestyle": ":",
            "grid.alpha": 0.65,
        }
    )


def save_figure(fig: plt.Figure, out_path: Path) -> None:
    fig.tight_layout()
    fig.savefig(out_path, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


def plot_urto_1d(out_dir: Path) -> Path:
    ratios = np.linspace(0.2, 5.0, 300)
    m1 = 1.0
    v1_i, v2_i = 6.0, 2.0
    v1_f, v2_f = elastic_collision_1d_ratio(ratios, m1, v1_i, v2_i)

    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    ax.plot(ratios, v1_f, label="v1_f (massa leggera)", color="#2563EB", linewidth=2.4)
    ax.plot(ratios, v2_f, label="v2_f (massa pesante)", color="#EA580C", linewidth=2.4)
    ax.axhline(0.0, color="#64748B", linestyle="--", linewidth=1.1)
    ax.set_title("Urto elastico 1D: velocità finali al variare di m2 / m1")
    ax.set_xlabel("Rapporto di massa m2 / m1")
    ax.set_ylabel("Velocità finale (m/s)")
    ax.grid(True)
    ax.legend(frameon=True)

    out_path = out_dir / "urto_1d.png"
    save_figure(fig, out_path)
    return out_path


def plot_urto_1d_casi(out_dir: Path, cases: Iterable[CollisionCase]) -> Path:
    case_list = list(cases)
    fig, axes = plt.subplots(1, len(case_list), figsize=(5.8 * len(case_list), 4.6))
    if len(case_list) == 1:
        axes = [axes]

    x = np.arange(2)
    width = 0.34

    for ax, case in zip(axes, case_list):
        v1_f, v2_f = elastic_collision_1d(case.m1, case.m2, case.v1_i, case.v2_i)
        ax.bar(x - width / 2, [case.v1_i, case.v2_i], width=width, label="Prima", color="#94A3B8")
        ax.bar(x + width / 2, [v1_f, v2_f], width=width, label="Dopo", color=["#2563EB", "#EA580C"])
        ax.axhline(0.0, color="#475569", linestyle="--", linewidth=1.0)
        ax.set_xticks(x)
        ax.set_xticklabels(["m1 (leggera)", "m2 (pesante)"])
        ax.set_ylabel("Velocità (m/s)")
        ax.set_ylim(-6.5, 8.8)
        ax.set_title(case.name)
        ax.grid(axis="y")
        ax.legend(loc="upper right", fontsize=8.5)

        dv1 = v1_f - case.v1_i
        y_text = v1_f - 1.6 if v1_f > -3.5 else v1_f + 1.5
        ax.annotate(
            f"Δv1 = {dv1:.1f} m/s",
            xy=(0 + width / 2, v1_f),
            xytext=(0.18, y_text),
            arrowprops={"arrowstyle": "->", "color": "#1E3A8A", "lw": 1.2},
            fontsize=8.5,
            fontweight="bold",
            color="#1E3A8A",
        )

    out_path = out_dir / "urto_1d_casi.png"
    save_figure(fig, out_path)
    return out_path


def plot_urto_1d_confronto_modelli(out_dir: Path) -> Path:
    m1, m2 = 1.0, 3.0
    v1_i, v2_i = 6.0, 1.0
    v1_f_el, v2_f_el = elastic_collision_1d(m1, m2, v1_i, v2_i)
    v_f_inel = inelastic_collision_1d(m1, m2, v1_i, v2_i)

    labels = ["m1 prima", "m2 prima", "m1 elastico", "m2 elastico", "Anelastico"]
    values = [v1_i, v2_i, v1_f_el, v2_f_el, v_f_inel]
    colors = ["#94A3B8", "#CBD5E1", "#2563EB", "#EA580C", "#0F766E"]

    fig, ax = plt.subplots(figsize=(9.0, 4.7))
    bars = ax.bar(labels, values, color=colors, width=0.56)
    ax.axhline(0.0, color="#475569", linestyle="--", linewidth=1.0)
    ax.set_ylabel("Velocità (m/s)")
    ax.set_ylim(-2.4, 7.0)
    ax.set_title(f"Confronto modelli 1D (m1={m1:.0f}, m2={m2:.0f}, v1i={v1_i:.0f}, v2i={v2_i:.0f} m/s)")
    ax.grid(axis="y")

    for bar, val in zip(bars, values):
        y_pos = val + 0.25 if val >= 0 else val - 0.55
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            y_pos,
            f"{val:.2f}",
            ha="center",
            va="bottom" if val >= 0 else "top",
            fontsize=9,
            fontweight="bold",
        )

    out_path = out_dir / "urto_1d_confronto_modelli.png"
    save_figure(fig, out_path)
    return out_path


def plot_urto_1d_energia_quantita_moto(out_dir: Path) -> Path:
    ratios = np.linspace(0.2, 5.0, 250)
    m1 = 1.0
    v1_i, v2_i = 6.0, 2.0
    m2 = ratios * m1
    v1_f, v2_f = elastic_collision_1d_ratio(ratios, m1, v1_i, v2_i)

    p_i = momentum_1d(m1, v1_i) + momentum_1d(m2, v2_i)
    p_f = momentum_1d(m1, v1_f) + momentum_1d(m2, v2_f)
    k_i = kinetic_energy(m1, v1_i) + kinetic_energy(m2, v2_i)
    k_f = kinetic_energy(m1, v1_f) + kinetic_energy(m2, v2_f)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))
    ax1.plot(ratios, p_i, label="p iniziale", color="#0F172A", linewidth=2.0)
    ax1.plot(ratios, p_f, label="p finale", color="#2563EB", linestyle="--", linewidth=2.0)
    ax1.set_title("Quantità di moto totale (1D ideale)")
    ax1.set_xlabel("m2 / m1")
    ax1.set_ylabel("p (kg·m/s)")
    ax1.grid(True)
    ax1.legend()

    ax2.plot(ratios, k_i, label="K iniziale", color="#0F172A", linewidth=2.0)
    ax2.plot(ratios, k_f, label="K finale", color="#EA580C", linestyle="--", linewidth=2.0)
    ax2.set_title("Energia cinetica totale (1D ideale)")
    ax2.set_xlabel("m2 / m1")
    ax2.set_ylabel("K (J)")
    ax2.grid(True)
    ax2.legend()

    out_path = out_dir / "urto_1d_bilanci.png"
    save_figure(fig, out_path)
    return out_path


def plot_urto_2d_vettori(out_dir: Path) -> Path:
    m1, m2 = 1.0, 2.0
    v1_i, v2_i = 5.0, 2.0
    a1, a2 = np.deg2rad(15.0), np.deg2rad(-10.0)
    b1, b2 = np.deg2rad(55.0), np.deg2rad(-35.0)

    p1_ix, p1_iy = m1 * v1_i * np.cos(a1), m1 * v1_i * np.sin(a1)
    p2_ix, p2_iy = m2 * v2_i * np.cos(a2), m2 * v2_i * np.sin(a2)
    p_tot_x, p_tot_y = p1_ix + p2_ix, p1_iy + p2_iy

    v1_f = 2.8
    rem_x = p_tot_x - m1 * v1_f * np.cos(b1)
    rem_y = p_tot_y - m1 * v1_f * np.sin(b1)
    v2_f = np.hypot(rem_x, rem_y) / m2

    p1_fx, p1_fy = m1 * v1_f * np.cos(b1), m1 * v1_f * np.sin(b1)
    p2_fx, p2_fy = m2 * v2_f * np.cos(b2), m2 * v2_f * np.sin(b2)

    fig, ax = plt.subplots(figsize=(8.0, 5.4))
    vectors = [
        (p1_ix, p1_iy, "#2563EB", "-", "p1 iniziale"),
        (p2_ix, p2_iy, "#EA580C", "-", "p2 iniziale"),
        (p_tot_x, p_tot_y, "#0F172A", "--", "p totale (conservato)"),
        (p1_fx, p1_fy, "#60A5FA", "-", "p1 finale (2D)"),
        (p2_fx, p2_fy, "#FDBA74", "-", "p2 finale (2D)"),
    ]
    for vx, vy, col, ls, lbl in vectors:
        ax.quiver(
            0.0,
            0.0,
            vx,
            vy,
            angles="xy",
            scale_units="xy",
            scale=1.0,
            color=col,
            linestyle=ls,
            label=lbl,
        )

    ax.axhline(0.0, color="#CBD5E1", linewidth=0.9)
    ax.axvline(0.0, color="#CBD5E1", linewidth=0.9)
    ax.set_xlim(-2.0, 12.5)
    ax.set_ylim(-6.5, 6.5)
    ax.set_aspect("equal")
    ax.set_xlabel("Componente x di p (kg·m/s)")
    ax.set_ylabel("Componente y di p (kg·m/s)")
    ax.set_title("Urto 2D: scomposizione vettoriale della quantità di moto")
    ax.grid(True)
    ax.legend(loc="upper left", fontsize=8.3)

    out_path = out_dir / "urto_2d_vettori.png"
    save_figure(fig, out_path)
    return out_path


def plot_attrito_arresto(out_dir: Path) -> Path:
    mu_piano = 0.25
    v0 = 5.0
    t_max = v0 / (mu_piano * G)
    t = np.linspace(0.0, t_max, 220)
    v_t = np.maximum(v0 - mu_piano * G * t, 0.0)
    s_max = (v0**2) / (2.0 * mu_piano * G)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))
    ax1.plot(t, v_t, color="#2563EB", linewidth=2.3, label="v(t) con attrito")
    ax1.set_title("Decelerazione sul piano con attrito")
    ax1.set_xlabel("Tempo t (s)")
    ax1.set_ylabel("Velocità (m/s)")
    ax1.grid(True)
    ax1.legend()

    ax2.bar(
        ["Massa leggera (m1)", "Massa pesante (m2)"],
        [s_max * 0.72, s_max],
        color=["#2563EB", "#EA580C"],
        width=0.52,
    )
    ax2.set_title("Arresto indicativo sul piano (a parità di spinta)")
    ax2.set_ylabel("Spazio relativo (u.a.)")
    ax2.grid(axis="y")

    out_path = out_dir / "attrito_arresto.png"
    save_figure(fig, out_path)
    return out_path


def plot_schema_tavolo_masse(out_dir: Path) -> Path:
    fig, ax = plt.subplots(figsize=(10.2, 4.2))
    ax.set_facecolor("#FFFFFF")

    table = patches.FancyBboxPatch(
        (1.4, 1.3),
        7.3,
        1.55,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor="#F1F5F9",
        edgecolor="#64748B",
        linewidth=1.8,
    )
    ax.add_patch(table)
    ax.plot([1.9, 1.9], [0.4, 1.3], color="#64748B", linewidth=3.0)
    ax.plot([8.2, 8.2], [0.4, 1.3], color="#64748B", linewidth=3.0)

    for x_pos, y_pos, label in [(0.75, 1.9, "Studente A"), (0.75, 0.7, "Studente B")]:
        ax.add_patch(patches.Circle((x_pos, y_pos + 0.92), 0.16, fill=False, edgecolor="#334155", lw=1.8))
        ax.plot([x_pos, x_pos], [y_pos + 0.35, y_pos + 0.76], color="#334155", lw=1.8)
        ax.plot([x_pos, x_pos - 0.18], [y_pos + 0.35, y_pos], color="#334155", lw=1.8)
        ax.plot([x_pos, x_pos + 0.18], [y_pos + 0.35, y_pos], color="#334155", lw=1.8)
        ax.plot([x_pos, x_pos + 0.36], [y_pos + 0.64, y_pos + 0.64], color="#334155", lw=1.8)
        ax.text(x_pos, y_pos - 0.28, label, ha="center", va="top", fontsize=8.5, color="#475569")

    ax.add_patch(patches.Circle((3.4, 2.08), 0.28, facecolor="#2563EB", edgecolor="#1E3A8A", lw=1.5))
    ax.text(3.4, 2.08, "m1", color="white", ha="center", va="center", fontsize=9.5, fontweight="bold")
    ax.annotate("", xy=(5.6, 2.08), xytext=(3.75, 2.08), arrowprops={"arrowstyle": "->", "color": "#2563EB", "lw": 2.4})
    ax.text(4.68, 2.4, "v1 (più veloce)", ha="center", fontsize=9, fontweight="bold", color="#1E3A8A")

    ax.add_patch(patches.Circle((6.7, 2.08), 0.45, facecolor="#EA580C", edgecolor="#9A3412", lw=1.5))
    ax.text(6.7, 2.08, "m2", color="white", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.annotate("", xy=(8.0, 2.08), xytext=(7.22, 2.08), arrowprops={"arrowstyle": "->", "color": "#EA580C", "lw": 2.0})
    ax.text(7.6, 2.62, "v2", ha="center", fontsize=9, fontweight="bold", color="#9A3412")

    ax.text(5.0, 3.55, "Lancio parallelo sul piano (m2 > m1): nessuna connessione tra le masse", ha="center", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.0)
    ax.axis("off")

    out_path = out_dir / "schema_tavolo_masse.png"
    save_figure(fig, out_path)
    return out_path


def plot_curva_limite(out_dir: Path, cases: Iterable[CurveCase]) -> Path:
    radii = np.linspace(15.0, 150.0, 250)
    fig, ax = plt.subplots(figsize=(8.8, 4.8))

    for case in cases:
        v_max = max_corner_speed(case.mu_s, radii)
        ax.plot(radii, v_max, label=case.name, color=case.color, linewidth=2.4)

    ax.set_title("Velocità limite in curva al variare del raggio")
    ax.set_xlabel("Raggio r (m)")
    ax.set_ylabel("Velocità massima v_max (m/s)")
    ax.grid(True)
    ax.legend(frameon=True)

    out_path = out_dir / "curva_limite.png"
    save_figure(fig, out_path)
    return out_path


def plot_piega_ideale(out_dir: Path) -> Path:
    speeds = np.linspace(5.0, 40.0, 220)
    fig, ax = plt.subplots(figsize=(8.8, 4.8))

    for radius, color in [(25.0, "#2563EB"), (50.0, "#0F766E"), (90.0, "#EA580C")]:
        angles = ideal_lean_angle_deg(speeds, radius)
        ax.plot(speeds, angles, label=f"r = {radius:.0f} m", color=color, linewidth=2.2)

    ax.set_title("Angolo di piega ideale θ al variare di v e r")
    ax.set_xlabel("Velocità v (m/s)")
    ax.set_ylabel("Angolo di piega θ (gradi)")
    ax.grid(True)
    ax.legend(frameon=True)

    out_path = out_dir / "piega_ideale.png"
    save_figure(fig, out_path)
    return out_path


def plot_accelerazione_centripeta(out_dir: Path) -> Path:
    speeds = np.linspace(5.0, 40.0, 220)
    fig, ax = plt.subplots(figsize=(8.8, 4.8))

    for radius, color in [(25.0, "#2563EB"), (50.0, "#0F766E"), (90.0, "#EA580C")]:
        ac = centripetal_accel(speeds, radius)
        ax.plot(speeds, ac, label=f"r = {radius:.0f} m", color=color, linewidth=2.2)

    ax.set_title("Accelerazione centripeta a_c = v^2 / r")
    ax.set_xlabel("Velocità v (m/s)")
    ax.set_ylabel("Accelerazione centripeta a_c (m/s^2)")
    ax.grid(True)
    ax.legend(frameon=True)

    out_path = out_dir / "accelerazione_centripeta.png"
    save_figure(fig, out_path)
    return out_path


def plot_schema_controsterzo(out_dir: Path) -> Path:
    fig, ax = plt.subplots(figsize=(9.8, 4.3))
    ax.set_facecolor("#FFFFFF")

    t = np.linspace(0.0, np.pi * 0.85, 220)
    x_curve = 6.2 - 3.2 * np.cos(t)
    y_curve = 0.6 + 2.4 * np.sin(t)
    ax.plot(x_curve, y_curve, color="#64748B", linewidth=14, alpha=0.25, solid_capstyle="round")
    ax.plot(x_curve, y_curve, color="#0F172A", linewidth=2.0, linestyle="--")

    ax.add_patch(patches.Circle((5.0, 2.3), 0.34, facecolor="#DC2626", edgecolor="#7F1D1D", lw=1.6))
    ax.text(5.0, 2.3, "MOTO", color="white", ha="center", va="center", fontsize=8, fontweight="bold")

    ax.annotate(
        "1. Controsterzo\n(colpetto opposto)",
        xy=(6.5, 2.7),
        xytext=(7.2, 3.3),
        arrowprops={"arrowstyle": "->", "color": "#2563EB", "lw": 2.0},
        fontsize=9.5,
        fontweight="bold",
        color="#1E3A8A",
    )
    ax.annotate(
        "2. Spinta centripeta\ndell'asfalto (verso interno)",
        xy=(3.4, 1.9),
        xytext=(0.8, 1.1),
        arrowprops={"arrowstyle": "->", "color": "#EA580C", "lw": 2.2},
        fontsize=9.5,
        fontweight="bold",
        color="#9A3412",
    )

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.2)
    ax.axis("off")
    ax.set_title("Controsterzo e spinta centripeta in curva")

    out_path = out_dir / "schema_controsterzo.png"
    save_figure(fig, out_path)
    return out_path


def main(out_dir: Path = Path("assets")) -> list[Path]:
    configure_style()
    out_dir.mkdir(parents=True, exist_ok=True)

    collision_cases = [
        CollisionCase("Caso A: m2 > m1 (4x, parallelo)", 1.0, 4.0, 6.0, 2.0),
        CollisionCase("Caso B: m2 >> m1 (10x, parallelo)", 1.0, 10.0, 6.0, 1.0),
    ]
    curve_cases = [
        CurveCase("Asciutto (μs = 0.9)", 0.9, "#2563EB"),
        CurveCase("Bagnato (μs = 0.4)", 0.4, "#EA580C"),
    ]

    generated = [
        plot_urto_1d(out_dir),
        plot_urto_1d_casi(out_dir, collision_cases),
        plot_urto_1d_confronto_modelli(out_dir),
        plot_urto_1d_energia_quantita_moto(out_dir),
        plot_urto_2d_vettori(out_dir),
        plot_attrito_arresto(out_dir),
        plot_schema_tavolo_masse(out_dir),
        plot_curva_limite(out_dir, curve_cases),
        plot_piega_ideale(out_dir),
        plot_accelerazione_centripeta(out_dir),
        plot_schema_controsterzo(out_dir),
    ]
    return generated


if __name__ == "__main__":
    files = main()
    for p in files:
        print(p)

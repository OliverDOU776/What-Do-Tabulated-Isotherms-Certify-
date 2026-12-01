"""Fig. 1: Where IAST reads tabulated isotherms (13X example and ISODB population)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import NullFormatter

from figstyle import (
    setup_style, mm, load_figdata, load_numbers, LOG_FMT, pow10_str,
    add_panel_label, place_inline_parts, save_figure,
    BLUE, BLUE_FILL, RED, BLACK, DARK_GREY, GREY, GREY_LIGHT,
)


def clean_pct(s: str) -> str:
    return str(s).replace("\\%", "%").replace("{,}", ",")


def main() -> None:
    setup_style()
    data = load_figdata("fig1")
    nums = load_numbers()

    ex = data["example"]
    n2 = ex["gases"]["N2"]
    pop = data["population"]

    fig = plt.figure(figsize=(mm(183), mm(62)))

    ax_a = fig.add_axes([0.068, 0.19, 0.275, 0.70])
    ax_b = fig.add_axes([0.425, 0.19, 0.265, 0.70])
    ax_c = fig.add_axes([0.765, 0.19, 0.215, 0.70])

    add_panel_label(fig, 0.014, 0.965, "a")
    add_panel_label(fig, 0.372, 0.965, "b")
    add_panel_label(fig, 0.715, 0.965, "c")

    # ---------------- Panel a: N2 isotherm on Zeolite 13X ----------------
    grid = np.array(n2["grid"], dtype=float)
    band_lo = np.array(n2["band_lo"], dtype=float)
    band_hi = np.array(n2["band_hi"], dtype=float)
    p_vis = np.array(n2["p_vis"], dtype=float)
    q_vis = np.array(n2["q_vis"], dtype=float)
    p_hid = np.array(n2["p_hid"], dtype=float)
    q_hid = np.array(n2["q_hid"], dtype=float)
    pmax_vis = float(n2["pmax_vis"])
    r_ends = ex["raoult_N2_at_interval_ends"]

    ax_a.fill_between(grid, band_lo, band_hi, color=BLUE_FILL, edgecolor="none", zorder=1)
    ax_a.plot(grid, band_lo, color=BLUE, lw=1.0, zorder=2)
    ax_a.plot(grid, band_hi, color=BLUE, lw=1.0, zorder=2)

    for fobj in n2["fits"].values():
        if fobj["within_tolerance"]:
            ax_a.plot(grid, np.array(fobj["q"], dtype=float), color=RED, lw=0.85, alpha=0.82, zorder=3)

    ax_a.axvline(pmax_vis, color=GREY_LIGHT, ls="--", lw=0.75, zorder=1.5)

    ax_a.scatter(p_vis, q_vis, s=16, facecolor=BLACK, edgecolor="white", linewidth=0.35, zorder=5)
    ax_a.scatter(p_hid, q_hid, s=18, facecolor="white", edgecolor=BLACK, linewidth=0.9, zorder=5)

    r_lo = float(r_ends[0])
    ax_a.scatter([r_lo], [13.8], marker="v", s=22, color=BLUE, zorder=6)
    ax_a.text(
        r_lo * 0.90, 15.2,
        f"IAST reads N\u2082: {r_lo:.0f} to {nums['ExRaoultUp']} bar \u2192",
        fontsize=6.5, color=BLUE, ha="right", va="bottom",
    )

    ax_a.scatter([0.027], [6.0], s=15, facecolor=BLACK, edgecolor="white", linewidth=0.35, zorder=5)
    ax_a.text(0.038, 6.0, f"Visible (\u2264{nums['ExPmaxZero']} bar)", fontsize=6.5, color=BLACK, ha="left", va="center")

    ax_a.scatter([0.027], [2.85], s=16, facecolor="white", edgecolor=BLACK, linewidth=0.85, zorder=5)
    ax_a.text(0.038, 2.85, f"Hidden (>{nums['ExPmaxZero']} bar)", fontsize=6.5, color=BLACK, ha="left", va="center")

    ax_a.plot([0.021, 0.033], [1.30, 1.30], color=RED, lw=1.1, zorder=5)
    ax_a.text(0.038, 1.30, "Within-tolerance fits", fontsize=6.5, color=RED, ha="left", va="center")

    ax_a.add_patch(Rectangle((0.021, 0.49), 0.012, 0.22, facecolor=BLUE_FILL, edgecolor=BLUE, lw=0.7, zorder=4))
    ax_a.text(0.038, 0.59, "Certified band", fontsize=6.5, color=BLUE, ha="left", va="center")

    ax_a.set_xscale("log")
    ax_a.set_yscale("log")
    ax_a.set_xlim(0.018, 38.0)
    ax_a.set_ylim(0.008, 28.0)
    ax_a.set_xticks([0.03, 0.1, 0.3, 1, 3, 10, 30])
    ax_a.xaxis.set_major_formatter(LOG_FMT)
    ax_a.xaxis.set_minor_formatter(NullFormatter())
    ax_a.set_yticks([0.01, 0.1, 1, 10])
    ax_a.yaxis.set_major_formatter(LOG_FMT)
    ax_a.yaxis.set_minor_formatter(NullFormatter())
    ax_a.set_xlabel("Pressure, p (bar)")
    ax_a.set_ylabel("N\u2082 loading on 13X, q (mmol g\u207b\u00b9)")

    # ---------------- Panel b: CO2/N2 selectivity intervals vs model fits ----------------
    s_fits = np.array(list(ex["fit_pairs_within_tolerance_S"].values()), dtype=float)
    cert_vis = np.array(ex["certified_visible"], dtype=float)
    cert_full = np.array(ex["certified_full"], dtype=float)
    tau = float(ex["threshold"])
    y_co2_pct = int(round(float(ex["y_CO2"]) * 100))
    y_n2_pct = 100 - y_co2_pct
    p_bar_lbl = f"{float(ex['P_bar']):g}"

    ax_b.axvline(tau, color=GREY, ls="--", lw=0.85, zorder=1)

    y_fits, y_vis, y_full = 2.0, 1.0, 0.0

    for sv in s_fits:
        ax_b.plot([sv, sv], [y_fits - 0.16, y_fits + 0.16], color=RED, lw=0.95, alpha=0.85, zorder=3)

    ax_b.plot(cert_vis, [y_vis, y_vis], color=BLUE, lw=2.8, solid_capstyle="butt", zorder=4)
    ax_b.plot([cert_vis[0], cert_vis[0]], [y_vis - 0.12, y_vis + 0.12], color=BLUE, lw=1.2, zorder=4)
    ax_b.plot([cert_vis[1], cert_vis[1]], [y_vis - 0.12, y_vis + 0.12], color=BLUE, lw=1.2, zorder=4)

    ax_b.plot(cert_full, [y_full, y_full], color=BLUE, lw=2.8, solid_capstyle="butt", zorder=4)
    ax_b.plot([cert_full[0], cert_full[0]], [y_full - 0.12, y_full + 0.12], color=BLUE, lw=1.2, zorder=4)
    ax_b.plot([cert_full[1], cert_full[1]], [y_full - 0.12, y_full + 0.12], color=BLUE, lw=1.2, zorder=4)

    ax_b.text(tau * 1.12, 2.52, f"Check: S \u2265 {int(tau)}", fontsize=6.5, color=GREY, ha="left", va="bottom")
    ax_b.text(
        430.0, y_fits + 0.24,
        f"{nums['ExFitN']} fit pairs: {nums['ExFitMin']} to {nums['ExFitMax']}",
        fontsize=6.5, color=RED, ha="left", va="bottom",
    )
    ax_b.text(
        430.0, y_vis + 0.20,
        f"{nums['ExLoZero']} to {nums['ExUpZero']}  (UNDETERMINED)",
        fontsize=6.5, color=BLUE, fontweight="bold", ha="left", va="bottom",
    )
    ax_b.text(
        430.0, y_full + 0.20,
        f"{nums['ExLoFull']} to {nums['ExUpFull']}  (YES)",
        fontsize=6.5, color=BLUE, fontweight="bold", ha="left", va="bottom",
    )

    ax_b.set_xscale("log")
    ax_b.set_xlim(110.0, 26000.0)
    ax_b.set_ylim(-0.48, 2.82)
    ax_b.set_yticks([y_full, y_vis, y_fits])
    ax_b.set_yticklabels([
        f"Certified\n(\u2264{nums['ExPmaxFull']} bar)",
        f"Certified\n(\u2264{nums['ExPmaxZero']} bar)",
        "Fitted\nmodels",
    ])
    ax_b.set_xticks([100, 300, 1000, 3000, 10000])
    ax_b.set_xticklabels(["100", "300", "1,000", "3,000", pow10_str(4)])
    ax_b.xaxis.set_minor_formatter(NullFormatter())
    ax_b.set_xlabel(f"CO\u2082/N\u2082 IAST selectivity, S ({p_bar_lbl} bar, {y_co2_pct}:{y_n2_pct})")

    # ---------------- Panel c: Population distributions of read / Pmax at Smax and Smin ----------------
    ratios = np.array(pop["raoult_over_pmax"], dtype=float)
    ratios_smin = np.array(pop["raoult_over_pmax_at_smin"], dtype=float)
    ratios_clipped = np.clip(ratios, 1e-2, 1e3)
    ratios_smin_clipped = np.clip(ratios_smin, 1e-2, 1e3)
    bins = np.logspace(-2, 3, 26)
    counts, edges = np.histogram(ratios_clipped, bins=bins)
    counts_smin, _ = np.histogram(ratios_smin_clipped, bins=bins)

    for i in range(len(counts)):
        left, right = edges[i], edges[i + 1]
        col = DARK_GREY if left >= 1.0 - 1e-9 else GREY_LIGHT
        ax_c.bar(
            left, counts[i], width=(right - left) * 0.90, align="edge",
            color=col, edgecolor="none", zorder=2,
        )

    ax_c.stairs(counts_smin, edges, color=BLUE, lw=1.10, zorder=3.5)

    ax_c.axvline(1.0, color=BLACK, ls="--", lw=0.8, zorder=4)
    ymax_c = max(int(np.max(counts)), int(np.max(counts_smin))) * 1.45
    ax_c.set_ylim(0, ymax_c)

    ax_c.set_xscale("log")
    ax_c.set_xlim(1e-2, 1.9e3)
    ax_c.set_xticks([0.01, 0.1, 1, 10, 100, 1000])
    ax_c.set_xticklabels(["0.01", "0.1", "1", "10", "100", "\u226510\u00b3"])
    ax_c.xaxis.set_minor_formatter(NullFormatter())
    ax_c.set_ylabel("Isotherm pairs")

    ax_c.text(
        1350.0, ymax_c * 0.97,
        f"Component B (n = {pop['n_pairs']:,})",
        fontsize=6.3, fontweight="bold", color=BLACK, ha="right", va="top",
    )
    ax_c.text(
        1350.0, ymax_c * 0.86,
        f"At S\u207a (bars): {clean_pct(pop['share_gt1'])} > 1",
        fontsize=6.3, fontweight="bold", color=DARK_GREY, ha="right", va="top",
    )
    ax_c.text(
        1350.0, ymax_c * 0.75,
        f"At S\u207b (line): {nums['PairExtMust']} > 1",
        fontsize=6.3, fontweight="bold", color=BLUE, ha="right", va="top",
    )

    fig.set_dpi(300)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    # Place Panel c x-axis label with >= 6 pt subscript aligned to Panel a's xlabel baseline
    bb_a = ax_a.xaxis.label.get_window_extent(renderer)
    _, y_lbl_fig = fig.transFigure.inverted().transform((0.0, bb_a.y0))
    xc_c = ax_c.get_position().x0 + 0.43 * ax_c.get_position().width
    place_inline_parts(
        fig, xc_c, y_lbl_fig,
        [("Read pressure of component B, r", False), ("B", True), (" / P", False), ("max", True)],
        fontsize=7.2, subsize=6.2, color=BLACK, align="center", va="bottom",
    )

    save_figure(fig, "fig1")


if __name__ == "__main__":
    main()

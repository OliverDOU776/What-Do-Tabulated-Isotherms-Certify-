"""Fig. 5: Laws, retrospective truncation tests and measurement-choice replay on measured mixtures."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import NullFormatter

from figstyle import (
    setup_style, mm, load_figdata, load_numbers,
    add_panel_label, place_inline_parts, place_vertical_parts, save_figure,
    BLUE, BLUE_FILL, RED, BLACK, DARK_GREY, GREY, GREY_LIGHT, GREY_PALE,
)


def main() -> None:
    setup_style()
    data = load_figdata("fig5")
    nums = load_numbers()

    hc = data["horizon_collapse"]
    ra = data["retro_above"]
    rb = data["retro_below"]
    rc = data["replay_choice"]

    fig = plt.figure(figsize=(mm(183), mm(118)))

    ax_a = fig.add_axes([0.074, 0.585, 0.312, 0.365])
    ax_b = fig.add_axes([0.502, 0.585, 0.472, 0.365])
    ax_c = fig.add_axes([0.126, 0.095, 0.260, 0.350])
    ax_d = fig.add_axes([0.625, 0.095, 0.349, 0.330])

    add_panel_label(fig, 0.012, 0.980, "a")
    add_panel_label(fig, 0.436, 0.980, "b")
    add_panel_label(fig, 0.012, 0.478, "c")
    add_panel_label(fig, 0.436, 0.478, "d")

    # ---------------- Panel a: Extrapolation-horizon collapse ----------------
    x = np.array(hc["x"], dtype=float)
    y = np.array(hc["y"], dtype=float)
    slope, intercept = float(hc["coef"][0]), float(hc["coef"][1])

    cmap_blue = LinearSegmentedColormap.from_list("cert_blue", ["#dce9f7", "#5a91c8", BLUE, "#0f3360"])
    ax_a.hexbin(x, y, gridsize=26, cmap=cmap_blue, mincnt=1, bins="log", linewidths=0.1, edgecolors="face", zorder=1)

    x_line = np.linspace(float(np.min(x)), float(np.max(x)), 100)
    ax_a.plot(x_line, slope * x_line + intercept, color=BLACK, lw=1.2, zorder=3)

    ax_a.text(
        -5.65, 2.05,
        f"R\u00b2 = {nums.get('CollapseRsq', hc['Rsq'])}\nn = {hc['n'].replace('{,}', ',')}",
        fontsize=6.5, fontweight="bold", color=BLACK, ha="left", va="top",
    )

    ax_a.set_xlim(-5.9, 0.9)
    ax_a.set_ylim(-3.8, 2.35)
    ax_a.set_xticks([-5, -3, -1, 1])
    ax_a.set_yticks([-3, -1, 1])
    ax_a.set_xlabel("ln[\u03b5(\u03c1 \u2212 1)]")

    # ---------------- Panel b: Retrospective width ratio above 1 bar ----------------
    pts = [p for p in ra["points"] if p["ratio_fixed"] is not None]
    rho_reach = np.array([min(float(p["rho"]), 1000.0) for p in pts if p["reach"]])
    rat_reach = np.array([float(p["ratio_fixed"]) for p in pts if p["reach"]])
    rho_short = np.array([min(float(p["rho"]), 1000.0) for p in pts if not p["reach"]])
    rat_short = np.array([float(p["ratio_fixed"]) for p in pts if not p["reach"]])

    ax_b.plot([0.92, 1350.0], [1.0, 1.0], color=GREY_LIGHT, ls="--", lw=0.8, zorder=1)
    ax_b.plot([3.0, 3.0], [0.0, 1.0], color=GREY_LIGHT, ls=":", lw=0.65, zorder=1)
    ax_b.plot([10.0, 10.0], [0.0, 1.0], color=GREY_LIGHT, ls=":", lw=0.65, zorder=1)

    ax_b.scatter(rho_short, rat_short, s=14, facecolor="white", edgecolor=GREY, linewidth=0.72, zorder=2)
    ax_b.scatter(rho_reach, rat_reach, s=20, facecolor=BLUE, edgecolor="white", linewidth=0.4, zorder=4)

    med_lo_r, med_lo_s = float(nums["RtFixLowReach"]), float(nums["RtFixLowShort"])
    med_mid_r, med_mid_s = float(nums["RtFixMidReach"]), float(nums["RtFixMidShort"])
    med_hi_r, med_hi_s = float(nums["RtFixHighReach"]), float(nums["RtFixHighShort"])

    ax_b.plot([1.05, 2.82], [med_lo_r, med_lo_r], color=BLUE, lw=1.3, zorder=3)
    ax_b.plot([1.05, 2.82], [med_lo_s, med_lo_s], color=GREY, lw=1.1, ls="-.", zorder=3)
    ax_b.plot([3.20, 9.30], [med_mid_r, med_mid_r], color=BLUE, lw=1.3, zorder=3)
    ax_b.plot([3.20, 9.30], [med_mid_s, med_mid_s], color=GREY, lw=1.1, ls="-.", zorder=3)
    ax_b.plot([11.5, 850.0], [med_hi_r, med_hi_r], color=BLUE, lw=1.3, zorder=3)
    ax_b.plot([11.5, 850.0], [med_hi_s, med_hi_s], color=GREY, lw=1.1, ls="-.", zorder=3)

    ax_b.text(1.72, 0.62, f"{nums['RtFixLowReach']}\n(n={nums['RtFixLowReachN']})",
              fontsize=6.2, fontweight="bold", color=BLUE, ha="center", va="top", linespacing=1.06)
    ax_b.text(1.72, 0.36, f"{nums['RtFixLowShort']}\n(n={nums['RtFixLowShortN']})",
              fontsize=6.2, color=GREY, ha="center", va="top", linespacing=1.06)

    ax_b.text(5.45, 0.35, f"{nums['RtFixMidReach']}\n(n={nums['RtFixMidReachN']})",
              fontsize=6.2, fontweight="bold", color=BLUE, ha="center", va="top", linespacing=1.06)
    ax_b.text(5.45, 0.17, f"{nums['RtFixMidShort']}\n(n={nums['RtFixMidShortN']})",
              fontsize=6.2, color=GREY, ha="center", va="top", linespacing=1.06)

    ax_b.text(42.0, 0.78, f"Falls short: {nums['RtFixHighShort']} (n = {nums['RtFixHighShortN']})",
              fontsize=6.3, color=GREY, ha="left", va="top")

    ax_b.set_xscale("log")
    ax_b.set_xlim(0.92, 1350.0)
    ax_b.set_ylim(0.0, 1.12)
    ax_b.set_xticks([1, 3, 10, 100, 1000])
    ax_b.set_xticklabels(["1", "3", "10", "100", "\u226510\u00b3"])
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.xaxis.set_minor_formatter(NullFormatter())
    ax_b.set_ylabel("Log-width ratio (after / before)")

    # ---------------- Panel c: Mirror test from below (< 0.1 bar) ----------------
    meds = rb["arms_median"]
    rows_c = [
        ("Weak (+1 pt)", float(meds["LW1"]), nums["RtLWOne"], DARK_GREY),
        ("Weak (+2 pts)", float(meds["LW2"]), nums["RtLWTwo"], DARK_GREY),
        ("Strong (+1 pt)", float(meds["LS1"]), nums["RtLSOne"], BLUE),
        ("Strong (+2 pts)", float(meds["LS2"]), nums["RtLSTwo"], BLUE),
        ("All (<0.1 bar)", float(meds["LF"]), nums["RtLF"], BLACK),
    ]
    yc = np.arange(len(rows_c), dtype=float)

    ax_c.axvline(1.0, color=GREY_LIGHT, ls="--", lw=0.8, zorder=1)
    for idx, (_lbl, val, txt, col) in enumerate(rows_c):
        ax_c.plot([val, 1.0], [idx, idx], color=col, lw=1.8, zorder=2)
        ax_c.scatter([val], [idx], s=22, color=col, zorder=3)
        ax_c.text(val - 0.010, idx, txt, fontsize=6.5, color=col,
                  fontweight="bold" if col == BLUE else "normal", ha="right", va="center")

    ax_c.invert_yaxis()
    ax_c.set_xlim(0.68, 1.03)
    ax_c.set_ylim(4.6, -0.7)
    ax_c.set_xticks([0.7, 0.8, 0.9, 1.0])
    ax_c.set_xticklabels(["0.7", "0.8", "0.9", "1.0"])
    ax_c.set_yticks(yc)
    ax_c.set_yticklabels([r[0] for r in rows_c])
    ax_c.set_xlabel(f"Median log-width ratio (n = {rb['n']:,})")

    # ---------------- Panel d: Measurement-choice replay on measured mixtures ----------------
    rows_d = [
        ("Mstar", "Uncertainty comparison (1 pt)", BLUE, "bold"),
        ("Mopp", "Opposite choice (1 pt)", DARK_GREY, "normal"),
        ("W", "Always B (>1 bar)", DARK_GREY, "normal"),
        ("S", "Always A (<0.1 bar)", DARK_GREY, "normal"),
        ("WS", "Both points", BLACK, "normal"),
        ("Full", "All dropped points", BLACK, "normal"),
    ]
    yd = np.arange(len(rows_d), dtype=float)

    # Highlight the uncertainty-comparison row
    ax_d.axhspan(-0.42, 0.42, color=BLUE_FILL, alpha=0.68, zorder=0.2)

    for idx, (rkey, _rlbl, col, fw) in enumerate(rows_d):
        entry = rc["arms"][rkey]
        c_est = float(entry["correct"]["est"])
        c_lo = float(entry["correct"]["lo"])
        c_hi = float(entry["correct"]["hi"])
        fn_est = float(entry["false_no"]["est"])

        ax_d.plot([0.0, 56.5], [idx, idx], color=GREY_PALE, lw=0.55, zorder=0.4)
        ax_d.plot([c_lo, c_hi], [idx, idx], color=col, lw=1.35, zorder=3)
        ax_d.plot([c_est], [idx], "o", color=col, ms=4.3, markerfacecolor=col, zorder=4)
        ax_d.plot(
            [fn_est], [idx], "D", color=RED, ms=3.8,
            markerfacecolor="white", markeredgewidth=1.05, zorder=5,
        )
        ax_d.text(
            66.8, idx, f"{c_est:.1f}",
            fontsize=6.3, color=BLUE if idx == 0 else DARK_GREY,
            fontweight=fw, ha="right", va="center",
        )

    ax_d.text(66.8, -0.72, "Correct", fontsize=6.2, color=DARK_GREY, ha="right", va="center")

    ax_d.invert_yaxis()
    ax_d.set_xlim(-1.5, 68.5)
    ax_d.set_ylim(len(rows_d) - 0.42, -1.05)
    ax_d.set_xticks([0, 15, 30, 45, 60])
    ax_d.set_yticks(yd)
    ax_d.set_yticklabels([r[1] for r in rows_d])
    for tick_lbl, (_rk, _rl, col, fw) in zip(ax_d.get_yticklabels(), rows_d):
        if fw == "bold":
            tick_lbl.set_fontweight("bold")
            tick_lbl.set_color(col)

    ax_d.set_xlabel(f"Per 100 scorable checks (n = {rc['n_scorable']:,}, {rc['n_pubs']} studies)")

    # Key above ax_d (using vector patches so only Calibri fonts are embedded)
    ax_d_key = fig.add_axes([0.625, 0.436, 0.349, 0.032])
    ax_d_key.set_xlim(0.0, 1.0)
    ax_d_key.set_ylim(0.0, 1.0)
    ax_d_key.axis("off")
    ax_d_key.plot([0.00, 0.07], [0.5, 0.5], color=BLUE, lw=1.35, clip_on=False)
    ax_d_key.plot([0.035], [0.5], "o", color=BLUE, ms=4.2, markerfacecolor=BLUE, clip_on=False)
    ax_d_key.text(0.09, 0.5, "Correct (95% CI)", fontsize=6.2, fontweight="bold", color=BLUE, ha="left", va="center")
    ax_d_key.plot([0.46], [0.5], "D", color=RED, ms=3.8, markerfacecolor="white", markeredgewidth=1.05, clip_on=False)
    ax_d_key.text(0.495, 0.5, "False no (stated limit not met)", fontsize=6.2, color=RED, ha="left", va="center")

    fig.set_dpi(300)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    # Place Panel a y-axis label with >= 6 pt subscripts ("hi", "lo")
    yc_a = ax_a.get_position().y0 + 0.5 * ax_a.get_position().height
    place_vertical_parts(
        fig, 0.022, yc_a,
        [("ln(q", False), ("hi", True), (" / q", False), ("lo", True), (" \u2212 1)", False)],
        fontsize=7.2, subsize=6.2, color=BLACK,
    )

    # Place "Reaches r_B: 0.28 (n = 3)" in Panel b with >= 6.0 pt subscript
    x_rb_fig, y_rb_fig = fig.transFigure.inverted().transform(ax_b.transData.transform((13.0, 0.16)))
    place_inline_parts(
        fig, x_rb_fig, y_rb_fig,
        [("Reaches r", False), ("B", True), (f": {nums['RtFixHighReach']} (n = {nums['RtFixHighReachN']})", False)],
        fontsize=6.3, subsize=6.0, color=BLUE, fontweight="bold", align="left", va="top",
    )

    # Place Panel b x-axis label with >= 6 pt subscripts ("B", "max") aligned to Panel a's xlabel baseline
    bb_a = ax_a.xaxis.label.get_window_extent(renderer)
    _, y_lbl_fig = fig.transFigure.inverted().transform((0.0, bb_a.y0))
    xc_b = ax_b.get_position().x0 + 0.5 * ax_b.get_position().width
    place_inline_parts(
        fig, xc_b, y_lbl_fig,
        [("Weak-gas extrapolation ratio, \u03c1 = r", False), ("B", True), (" / P", False), ("max", True)],
        fontsize=7.2, subsize=6.2, color=BLACK, align="center", va="bottom",
    )

    save_figure(fig, "fig5")


if __name__ == "__main__":
    main()

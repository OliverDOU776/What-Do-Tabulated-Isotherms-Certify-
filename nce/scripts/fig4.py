"""Fig. 4: Case-study replay of an archived CO2/CH4 pressure-swing screen."""
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter

from figstyle import (
    setup_style, mm, load_figdata, load_numbers, pow10_str,
    add_panel_label, save_figure,
    BLUE, RED, TEAL, BLACK, DARK_GREY, GREY, GREY_PALE,
)

SHORT_NAMES = {
    "Cu(BDC) (60mL DMF 100W Microwave)": "Cu(BDC) (microwave)",
    "TPA-Activated at 90C": "Sr-UPRM-5 (TPA, 90 \u00b0C)",
    "TPA-Activated at 180C": "Sr-UPRM-5 (TPA, 180 \u00b0C)",
}


def main() -> None:
    setup_style()
    data = load_figdata("fig4")
    nums = load_numbers()

    top10 = data["top10"]
    ch4 = data["first_ranked_CH4_record"]
    swing = data["screen"]["swing_bar"]

    fig = plt.figure(figsize=(mm(183), mm(68)))

    ax_a = fig.add_axes([0.235, 0.17, 0.345, 0.74])
    ax_b_top = fig.add_axes([0.665, 0.63, 0.310, 0.28])
    ax_b_bot = fig.add_axes([0.665, 0.17, 0.310, 0.37])

    add_panel_label(fig, 0.012, 0.965, "a")
    add_panel_label(fig, 0.605, 0.965, "b")

    # ---------------- Panel a: Archived PSA top 10, Langmuir-site and monotone 1% ranges ----------------
    inf_cap = 36000.0
    y_rows = np.arange(len(top10), dtype=float)
    ylabels = []

    for idx, row in enumerate(top10):
        rk = row["rank"]
        raw_name = row["material"]
        cls_status = row["class_status"]
        cf_eval = bool(row["class_free_evaluable"])
        disp_name = SHORT_NAMES.get(raw_name, raw_name)
        disp_name = f"{rk}. {disp_name} *" if cls_status == "outside_class" else f"{rk}. {disp_name}"
        ylabels.append(disp_name)

        score = float(row["PSA_published"])
        iv_cl = row["class_interval_witnessed"]
        iv_cf = row["class_free_interval_1pct"]
        out_win = bool(row["read_outside_window"])

        has_cl = cls_status == "in_class" and iv_cl is not None
        y_cl = idx - 0.15
        y_cf = idx + 0.15 if has_cl else idx

        if has_cl:
            lo_cl, hi_cl = max(float(iv_cl[0]), 10.0), float(iv_cl[1])
            ax_a.plot([lo_cl, hi_cl], [y_cl, y_cl], color=BLUE, lw=1.7, zorder=3)
            ax_a.plot([lo_cl, lo_cl], [y_cl - 0.11, y_cl + 0.11], color=BLUE, lw=1.0, zorder=3)
            ax_a.plot([hi_cl, hi_cl], [y_cl - 0.11, y_cl + 0.11], color=BLUE, lw=1.0, zorder=3)

        if cf_eval and iv_cf is not None:
            lo = max(float(iv_cf[0]), 10.0)
            hi_raw = float(iv_cf[1])
            is_inf = math.isinf(hi_raw)
            hi = inf_cap if is_inf else hi_raw
            ax_a.plot([lo, hi], [y_cf, y_cf], color=TEAL, lw=1.6, zorder=2)
            ax_a.plot([lo, lo], [y_cf - 0.11, y_cf + 0.11], color=TEAL, lw=0.95, zorder=2)
            if is_inf:
                ax_a.scatter([hi], [y_cf], marker=">", s=18, color=TEAL, zorder=3)
                ax_a.text(hi * 1.12, y_cf, "\u221e", fontsize=6.8, color=TEAL, ha="left", va="center")
            else:
                ax_a.plot([hi, hi], [y_cf - 0.11, y_cf + 0.11], color=TEAL, lw=0.95, zorder=2)
        elif cls_status == "record_missing":
            ax_a.text(score * 1.32, idx, "record not in parsed set", fontsize=6.5, color=GREY, ha="left", va="center")
        else:
            ax_a.text(score * 1.32, idx, "range not evaluable", fontsize=6.5, color=GREY, ha="left", va="center")

        if out_win:
            ax_a.scatter([score], [idx], s=22, facecolor="white", edgecolor=RED, linewidth=1.15, zorder=5)
        else:
            ax_a.scatter([score], [idx], s=20, facecolor=BLACK, edgecolor="white", linewidth=0.4, zorder=5)

    ax_a.invert_yaxis()
    ax_a.set_xscale("log")
    ax_a.set_xlim(10.0, 95000.0)
    ax_a.set_ylim(9.65, -2.15)
    ax_a.set_yticks(y_rows)
    ax_a.set_yticklabels(ylabels)
    ax_a.set_xticks([10, 100, 1000, 10000])
    ax_a.set_xticklabels(["10", "100", "1,000", pow10_str(4)])
    ax_a.xaxis.set_minor_formatter(NullFormatter())
    ax_a.set_xlabel("CO\u2082/CH\u2084 pressure-swing score")

    ax_a.scatter([15.0], [-1.55], s=18, facecolor=BLACK, edgecolor="white", linewidth=0.4, zorder=4)
    ax_a.text(21.5, -1.55, "In window", fontsize=6.5, color=BLACK, va="center")
    ax_a.scatter([340.0], [-1.55], s=20, facecolor="white", edgecolor=RED, linewidth=1.1, zorder=4)
    ax_a.text(485.0, -1.55, "Outside window", fontsize=6.5, color=RED, va="center")

    ax_a.plot([12.5, 22.5], [-0.82, -0.82], color=BLUE, lw=1.8, zorder=3)
    ax_a.text(28.0, -0.82, "Langmuir class", fontsize=6.5, color=BLUE, va="center")
    ax_a.plot([250.0, 440.0], [-0.82, -0.82], color=TEAL, lw=1.8, zorder=3)
    ax_a.text(535.0, -0.82, "Monotone 1% (* outside class)", fontsize=6.5, color=TEAL, va="center")

    # ---------------- Panel b (top): Full digitised CH4 record ----------------
    p_ch4 = np.array(ch4["p"], dtype=float)
    q_ch4 = np.array(ch4["q"], dtype=float)
    px_mmol = float(ch4["mmol_per_pixel"])

    ax_b_top.axvspan(float(swing[0]), float(swing[1]), color=GREY_PALE, zorder=1)
    ax_b_top.plot(p_ch4, q_ch4, "-", color=GREY, lw=0.85, zorder=2)
    ax_b_top.scatter(p_ch4, q_ch4, s=14, color=BLACK, zorder=3)
    ax_b_top.text(
        6.2, 0.215,
        f"MCM-41-aminopyridine CH\u2084 (\u2264{nums['RpTopPmaxCh']} bar)\nUpward curvature \u2192 outside class",
        fontsize=6.5, color=BLACK, ha="left", va="top",
    )
    ax_b_top.set_xlim(0.0, 30.5)
    ax_b_top.set_ylim(0.0, 0.265)
    ax_b_top.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax_b_top.set_yticks([0.0, 0.1, 0.2])
    ax_b_top.set_ylabel("q (mmol g\u207b\u00b9)")

    # ---------------- Panel b (bottom): Zoom on swing window vs 1-pixel scale ----------------
    mask_low = p_ch4 <= 6.8
    ax_b_bot.axhspan(0.0, px_mmol, color=GREY_PALE, zorder=1)
    ax_b_bot.axhline(px_mmol, color=DARK_GREY, ls="--", lw=0.85, zorder=2)
    ax_b_bot.plot([float(swing[0]), float(swing[0])], [0.0, px_mmol * 0.94], color=RED, ls=":", lw=0.85, zorder=2)
    ax_b_bot.plot([float(swing[1]), float(swing[1])], [0.0, px_mmol * 0.94], color=RED, ls=":", lw=0.85, zorder=2)

    ax_b_bot.plot(p_ch4[mask_low], q_ch4[mask_low], "-", color=GREY, lw=0.85, zorder=3)
    ax_b_bot.scatter(p_ch4[mask_low], q_ch4[mask_low], s=18, color=BLACK, zorder=4)

    ax_b_bot.text(
        0.22, px_mmol + 0.00045,
        f"1 pixel of source plot = {nums['RpPixel']} mmol g\u207b\u00b9",
        fontsize=6.5, color=DARK_GREY, fontweight="bold", ha="left", va="bottom",
    )
    ax_b_bot.text(
        1.18, 0.0033,
        f"{swing[0]} to {swing[1]} bar \u0394q = {nums['RpTopWCch']}\n({nums['RpWCPixels']} pixel \u2192 rank {ch4['rank_range_one_pixel'][0]} to {nums['RpRankLoPixel']})",
        fontsize=6.5, color=RED, ha="left", va="center",
    )

    ax_b_bot.set_xlim(0.0, 6.6)
    ax_b_bot.set_ylim(0.0, 0.0082)
    ax_b_bot.set_xticks([0, 1, 2, 3, 4, 5, 6])
    ax_b_bot.set_yticks([0.0, 0.003, 0.006])
    ax_b_bot.set_yticklabels(["0", "0.003", "0.006"])
    ax_b_bot.set_xlabel("CH\u2084 pressure, p (bar)")
    ax_b_bot.set_ylabel("q (mmol g\u207b\u00b9)")

    save_figure(fig, "fig4")


if __name__ == "__main__":
    main()

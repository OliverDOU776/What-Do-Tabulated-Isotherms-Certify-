"""Fig. 3: Ambient ranking landscape and constraint-aware leader selection across NIST ISODB."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import NullFormatter

from figstyle import (
    setup_style, mm, load_figdata, load_numbers, GAS_LABELS, pow10_str,
    add_panel_label, save_figure,
    BLUE, RED, BLACK, DARK_GREY, GREY, GREY_LIGHT,
)


def main() -> None:
    setup_style()
    data = load_figdata("fig3")
    nums = load_numbers()

    cat = data["caterpillar"]
    rows = cat["rows"]
    gp = data["gas_pairs"]
    ca = data["constraint_aware"]

    fig = plt.figure(figsize=(mm(183), mm(112)))

    ax_a = fig.add_axes([0.070, 0.495, 0.465, 0.455])
    ax_b = fig.add_axes([0.655, 0.495, 0.330, 0.432])
    ax_c = fig.add_axes([0.300, 0.088, 0.595, 0.258])

    add_panel_label(fig, 0.014, 0.980, "a")
    add_panel_label(fig, 0.560, 0.980, "b")
    add_panel_label(fig, 0.014, 0.402, "c")

    # ---------------- Panel a: Caterpillar of CO2/N2 certified intervals ----------------
    n_rows = len(rows)
    best_lo = float(cat["largest_lower_bound_lnS"]) / np.log(10.0)

    for idx, r in enumerate(rows, start=1):
        y0 = float(r["lnS_lo"]) / np.log(10.0)
        y1 = float(r["lnS_up"]) / np.log(10.0)
        poss = bool(r["possible_first"])
        ax_a.plot(
            [idx, idx], [y0, y1],
            color=BLUE if poss else GREY_LIGHT,
            lw=0.95 if poss else 0.65,
            alpha=0.90 if poss else 0.85,
            zorder=3 if poss else 1,
        )

    dsl_x, dsl_y = [], []
    for idx, r in enumerate(rows, start=1):
        if r["lnS_dsl"] is not None:
            dsl_x.append(idx)
            dsl_y.append(float(r["lnS_dsl"]) / np.log(10.0))
    ax_a.scatter(dsl_x, dsl_y, s=4.5, color=RED, edgecolors="none", zorder=4)

    ax_a.axhline(best_lo, color=BLACK, ls="--", lw=0.75, zorder=2)

    # Labels in open right/upper whitespace of Panel a
    ax_a.text(
        n_rows * 0.98, 6.45,
        f"CO\u2082/N\u2082 ({cat['T_window'][0]} to {cat['T_window'][1]} K, {cat['P_bar']:.0f} bar, 15:85)",
        fontsize=6.5, fontweight="bold", color=BLACK, ha="right", va="top",
    )
    ax_a.text(
        n_rows * 0.98, 5.65,
        f"In contention: {nums['AmbCoNiPoss']} / {nums['AmbCoNiMats']} materials",
        fontsize=6.4, color=BLUE, fontweight="bold", ha="right", va="top",
    )
    ax_a.scatter([103.0], [4.68], s=8.5, color=RED, edgecolors="none", zorder=5)
    ax_a.text(
        n_rows * 0.98, 4.92,
        f"Least-squares dual-site Langmuir fit\n({nums['FigThreeFitOut']}/{nums['FigThreeFitN']} outside: exceed H; {nums['FigThreeFitTol']} also > \u03b5)",
        fontsize=6.4, color=RED, ha="right", va="top", linespacing=1.20,
    )
    ax_a.text(
        n_rows * 0.98, best_lo + 0.18,
        "Largest certified lower bound",
        fontsize=6.4, color=BLACK, ha="right", va="bottom",
    )

    ax_a.set_xlim(0, n_rows + 3)
    ax_a.set_ylim(-1.1, 6.9)
    ax_a.set_yticks([-1, 0, 1, 2, 3, 4, 5, 6])
    ax_a.set_yticklabels(["0.1", "1", "10", "100", "1,000", pow10_str(4), pow10_str(5), pow10_str(6)])
    ax_a.yaxis.set_minor_formatter(NullFormatter())
    ax_a.set_xlabel("Record pairs sorted by certified upper bound")
    ax_a.set_ylabel("CO\u2082/N\u2082 IAST selectivity, S")

    # ---------------- Panel b: Matched materials breakdown per gas pair ----------------
    items = sorted(gp.items(), key=lambda kv: (-kv[1]["matched"], -kv[1]["materials"], -kv[1]["possible_first"]))
    y_pos = np.arange(len(items), dtype=float)
    labels = [GAS_LABELS.get(kv[0], kv[0]) for kv in items]

    for yp, (_, info) in zip(y_pos, items):
        n_mat = float(info["matched"])
        w_cont = info["possible_first"] / n_mat * 100.0
        w_elim = info["eliminated"] / n_mat * 100.0
        w_unev = info["unevaluated"] / n_mat * 100.0

        ax_b.barh(yp, w_cont, left=0.0, height=0.64, color=BLUE, edgecolor="none", zorder=3)
        ax_b.barh(yp, w_elim, left=w_cont, height=0.64, color=GREY_LIGHT, edgecolor="none", zorder=2.5)
        ax_b.barh(
            yp, w_unev, left=w_cont + w_elim, height=0.64,
            color="white", edgecolor=GREY, linewidth=0.55, zorder=2.8,
        )
        ax_b.text(
            102.8, yp,
            f"{info['possible_first']} / {info['materials']} / {info['matched']}",
            fontsize=6.1, color=BLACK, ha="left", va="center", zorder=4,
        )

    ax_b.text(
        146.0, -0.82, "contenders / evaluated / matched",
        fontsize=6.0, color=DARK_GREY, ha="right", va="center",
    )

    ax_b.invert_yaxis()
    ax_b.set_xlim(0.0, 147.0)
    ax_b.set_ylim(len(items) - 0.44, -1.12)
    ax_b.spines["bottom"].set_bounds(0.0, 100.0)
    ax_b.set_xticks([0, 25, 50, 75, 100])
    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels(labels)
    ax_b.set_xlabel("Matched materials (%)", x=50.0 / 147.0)

    ax_b_key = fig.add_axes([0.582, 0.948, 0.404, 0.030])
    ax_b_key.set_xlim(0.0, 1.0)
    ax_b_key.set_ylim(0.0, 1.0)
    ax_b_key.axis("off")
    ax_b_key.add_patch(Rectangle((0.00, 0.22), 0.044, 0.56, facecolor=BLUE, edgecolor="none"))
    ax_b_key.text(0.055, 0.50, "Contenders", fontsize=6.1, color=BLUE, fontweight="bold", ha="left", va="center")
    ax_b_key.add_patch(Rectangle((0.33, 0.22), 0.044, 0.56, facecolor=GREY_LIGHT, edgecolor="none"))
    ax_b_key.text(0.385, 0.50, "Certifiably beaten", fontsize=6.1, color=BLACK, ha="left", va="center")
    ax_b_key.add_patch(Rectangle((0.73, 0.22), 0.044, 0.56, facecolor="white", edgecolor=GREY, linewidth=0.55))
    ax_b_key.text(0.785, 0.50, "Unevaluated", fontsize=6.1, color=DARK_GREY, ha="left", va="center")

    # ---------------- Panel c: Top-10 pairwise order classes by leader-selection rule ----------------
    rule_specs = [
        ("lo_k10", "Lower endpoint S\u207b (\u03ba = 10)", "bold"),
        ("lo_k100", "Lower endpoint S\u207b (\u03ba = 100)", "normal"),
        ("lo_k1000", "Lower endpoint S\u207b (\u03ba = 1,000)", "normal"),
        ("proj_k10", "Dual-site fit projected onto interval (\u03ba = 10)", "normal"),
        ("mid_k10", "Interval log-midpoint (\u03ba = 10)", "normal"),
        ("dsl_k10", "Dual-site point fit, current practice (\u03ba = 10)", "normal"),
    ]
    yc = np.arange(len(rule_specs), dtype=float)
    REV_COL = "#dfe6ee"

    for idx, (rkey, _rlbl, fw) in enumerate(rule_specs):
        info = ca[rkey]
        n_cert = int(info["certified"])
        n_rev = int(info["reversible"])
        n_opp = int(info["forced_opposite"])
        w_med = float(info["leader_width_median"])

        ax_c.barh(idx, n_cert, left=0.0, height=0.62, color=BLUE, edgecolor="none", zorder=3)
        ax_c.barh(idx, n_rev, left=float(n_cert), height=0.62, color=REV_COL, edgecolor=GREY, linewidth=0.45, zorder=2.5)
        if n_opp > 0:
            ax_c.barh(idx, n_opp, left=float(n_cert + n_rev), height=0.62, color=RED, edgecolor="none", zorder=3)

        ax_c.text(
            0.5 * n_cert, idx, f"{n_cert}",
            fontsize=6.2, fontweight="bold", color="white", ha="center", va="center", zorder=4,
        )
        ax_c.text(
            n_cert + 0.5 * n_rev, idx, f"{n_rev}",
            fontsize=6.2, color=BLACK, ha="center", va="center", zorder=4,
        )
        if n_opp > 0:
            ax_c.text(
                n_cert + n_rev + 0.5 * n_opp, idx, f"{n_opp}",
                fontsize=6.2, fontweight="bold", color="white", ha="center", va="center", zorder=4,
            )

        ax_c.text(
            560.0, idx, f"{w_med:.2f}",
            fontsize=6.3, fontweight=fw, color=BLUE if idx == 0 else DARK_GREY, ha="right", va="center",
        )

    ax_c.text(560.0, -0.68, "Leader ln S width", fontsize=6.2, color=DARK_GREY, ha="right", va="center")

    ax_c.invert_yaxis()
    ax_c.set_xlim(0.0, 566.0)
    ax_c.set_ylim(len(rule_specs) - 0.42, -0.92)
    ax_c.set_xticks([0, 100, 200, 300, 400, 495])
    ax_c.set_yticks(yc)
    ax_c.set_yticklabels([r[1] for r in rule_specs], fontsize=6.4)
    for tick_lbl, rspec in zip(ax_c.get_yticklabels(), rule_specs):
        if rspec[2] == "bold":
            tick_lbl.set_fontweight("bold")
            tick_lbl.set_color(BLUE)
    ax_c.set_xlabel(f"Top-10 pairwise orders across {nums['AmbNGasPairs']} ambient gas pairs ({nums['RankOrdTotal']} orders)")

    # Header and legend strip above Panel c
    fig.text(
        0.032, 0.398,
        "Top-10 leader-selection rules and pairwise order classes",
        fontsize=7.0, fontweight="bold", color=BLACK, ha="left", va="top",
    )
    ax_c_key = fig.add_axes([0.455, 0.362, 0.510, 0.032])
    ax_c_key.set_xlim(0.0, 1.0)
    ax_c_key.set_ylim(0.0, 1.0)
    ax_c_key.axis("off")
    ax_c_key.add_patch(Rectangle((0.00, 0.22), 0.036, 0.56, facecolor=BLUE, edgecolor="none"))
    ax_c_key.text(0.046, 0.50, "Certified (selected order)", fontsize=6.2, color=BLUE, fontweight="bold", ha="left", va="center")
    ax_c_key.add_patch(Rectangle((0.39, 0.22), 0.036, 0.56, facecolor=REV_COL, edgecolor=GREY, linewidth=0.5))
    ax_c_key.text(0.436, 0.50, "Witness-reversible", fontsize=6.2, color=BLACK, ha="left", va="center")
    ax_c_key.add_patch(Rectangle((0.72, 0.22), 0.036, 0.56, facecolor=RED, edgecolor="none"))
    ax_c_key.text(0.766, 0.50, "Forced opposite", fontsize=6.2, color=RED, ha="left", va="center")

    save_figure(fig, "fig3")


if __name__ == "__main__":
    main()

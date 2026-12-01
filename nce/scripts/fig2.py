"""Fig. 2: Certified intervals and decisions across held-out points, known truth and measured mixtures."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from figstyle import (
    setup_style, mm, load_figdata, load_numbers, clean_tex, tex_to_float,
    add_panel_label, place_inline_parts, save_figure,
    BLUE, RED, ORANGE, TEAL, BLACK, DARK_GREY, GREY, GREY_LIGHT, GREY_PALE,
)


def add_panel_header(fig: plt.Figure, x0: float, y_top: float, title: str, subtitle: str) -> None:
    """Place a two-line panel header naming the task/scoring rule and population."""
    fig.text(x0, y_top, title, fontsize=7.0, fontweight="bold", color=BLACK, ha="left", va="top")
    fig.text(x0, y_top - 0.020, subtitle, fontsize=6.3, color=DARK_GREY, ha="left", va="top")


def main() -> None:
    setup_style()
    data = load_figdata("fig2")
    nums = load_numbers()

    hp = data["hidden_points"]
    rl = data["record_level"]
    kt = data["known_truth"]
    mix = data["mixtures"]
    dec = data["decisions"]

    fig = plt.figure(figsize=(mm(183), mm(188)))

    # 3-row layout:
    # Row 1: a (top/mid broken pointwise + bottom record-level strip) and b (known-truth decisions)
    # Row 2: c (measured mixture coverage) and d (held-out publication benchmark)
    # Row 3: e left (false share of yes calls) and e right (outcomes among measured positives)
    ax_a_top = fig.add_axes([0.068, 0.862, 0.398, 0.078])
    ax_a_bot = fig.add_axes([0.068, 0.758, 0.398, 0.092])
    ax_a_rec = fig.add_axes([0.206, 0.576, 0.260, 0.104])
    ax_b = fig.add_axes([0.558, 0.638, 0.418, 0.302])

    ax_c = fig.add_axes([0.068, 0.312, 0.288, 0.172])
    ax_d_in = fig.add_axes([0.562, 0.312, 0.196, 0.150])
    ax_d_out = fig.add_axes([0.780, 0.312, 0.200, 0.150])

    ax_e_left = fig.add_axes([0.068, 0.055, 0.412, 0.132])
    ax_e_right = fig.add_axes([0.558, 0.055, 0.420, 0.132])

    add_panel_label(fig, 0.012, 0.988, "a")
    add_panel_label(fig, 0.504, 0.988, "b")
    add_panel_label(fig, 0.012, 0.538, "c")
    add_panel_label(fig, 0.404, 0.538, "d")
    add_panel_label(fig, 0.012, 0.252, "e")

    add_panel_header(
        fig, 0.068, 0.986,
        "Held-out pure-gas loading coverage",
        f"Hidden loadings ({hp['n_records']} ISODB records, \u226410 bar): pointwise (\u00b1e) and record-level",
    )
    add_panel_header(
        fig, 0.558, 0.986,
        "Known-truth threshold decisions",
        f"Synthetic threshold checks ({clean_tex(kt['TruthCapN'])} tasks, \u03ba = 10); wrong among decided",
    )
    add_panel_header(
        fig, 0.068, 0.536,
        "Measured-mixture selectivity coverage",
        f"{nums['MixAllN']} measured mixture points; selectivity S in interval",
    )
    add_panel_header(
        fig, 0.428, 0.536,
        "Margin-transfer mixture threshold benchmark",
        f"{nums['BenchAllChecks']} checks on {nums['BenchPubs']} publications, disjoint margin transfer; wrong among decided",
    )
    add_panel_header(
        fig, 0.068, 0.250,
        "False share of yes calls by threshold",
        f"Margin-transfer checks ({nums['BenchAllChecks']} all, {nums['BenchAllEnsSubN']} ensemble); yes calls are shortlists",
    )
    pos_ens_all = int(dec["positives_by_tau"]["all"]["ensemble_common"]["ce"]["positives"])
    add_panel_header(
        fig, 0.558, 0.250,
        "Outcomes among measured positives by threshold",
        f"Measured positives ({nums['PosN']} all, {pos_ens_all:,} ensemble common); n above bars",
    )

    # ---------------- Panel a (upper): Pointwise hidden-point coverage (broken y-axis) ----------------
    bins = hp["bins"]
    xs = np.arange(len(bins), dtype=float)
    cov_cert = [hp["coverage"][b]["certified"] * 100.0 for b in bins]
    cov_dual = [hp["coverage"][b]["dual_site"] * 100.0 for b in bins]
    cov_shape = [hp["coverage"][b]["shape_only"] * 100.0 for b in bins]
    cov_ens = [hp["coverage"][b]["ensemble"] * 100.0 for b in bins]
    cov_best = [hp["coverage"][b]["best_fit"] * 100.0 for b in bins]
    target_pct = float(hp["target"]) * 100.0

    ax_a_top.plot([-0.15, 2.06], [target_pct, target_pct], color=GREY_LIGHT, ls="--", lw=0.8, zorder=1)
    ax_a_top.plot(xs - 0.035, cov_shape, "-s", color=TEAL, lw=1.15, ms=3.5, zorder=3)
    ax_a_top.plot(xs, cov_cert, "-o", color=BLUE, lw=1.45, ms=4.0, zorder=5)
    ax_a_top.plot(xs + 0.035, cov_dual, "--v", color=DARK_GREY, lw=1.1, ms=3.6, zorder=4)

    ax_a_top.text(2.14, 99.3, f"Shape-only ({cov_shape[-1]:.1f}%)", fontsize=6.3, color=TEAL, va="center")
    ax_a_top.text(2.14, 96.4, f"Certified ({cov_cert[-1]:.1f}%)", fontsize=6.3, fontweight="bold", color=BLUE, va="center")
    ax_a_top.text(2.14, 93.4, f"Dual-site set, C\u2082 ({cov_dual[-1]:.1f}%)", fontsize=6.3, color=DARK_GREY, va="center")
    ax_a_top.text(-0.04, 93.6, f"{int(target_pct)}% target", fontsize=6.2, color=GREY, ha="left", va="top")

    ax_a_top.set_xlim(-0.18, 3.85)
    ax_a_top.set_ylim(90.0, 100.9)
    ax_a_top.set_yticks([90, 95, 100])
    ax_a_top.spines["bottom"].set_visible(False)
    ax_a_top.tick_params(bottom=False, labelbottom=False)

    ax_a_bot.plot(xs, cov_ens, "-^", color=ORANGE, lw=1.15, ms=3.8, zorder=3)
    ax_a_bot.plot(xs, cov_best, "-D", color=RED, lw=1.15, ms=3.5, zorder=3)
    ax_a_bot.text(2.14, cov_ens[-1], f"Ensemble ({cov_ens[-1]:.1f}%)", fontsize=6.3, color=ORANGE, va="center")
    ax_a_bot.text(2.14, cov_best[-1] + 3.0, f"Best fit ({cov_best[-1]:.1f}%)", fontsize=6.3, color=RED, va="center")

    ax_a_bot.set_xlim(-0.18, 3.85)
    ax_a_bot.set_ylim(0.0, 86.0)
    ax_a_bot.set_xticks(xs)
    ax_a_bot.set_yticks([0, 20, 40, 60, 80])
    ax_a_bot.set_xticklabels([b.replace("-", " to ") + "\u00d7" for b in bins])

    brk_dx, brk_dy = 0.0045, 0.0030
    for y_brk in (0.850, 0.862):
        fig.lines.append(
            plt.Line2D(
                [0.068 - brk_dx, 0.068 + brk_dx],
                [y_brk - brk_dy, y_brk + brk_dy],
                transform=fig.transFigure, color=BLACK, lw=0.65, clip_on=False,
            )
        )
    fig.text(0.017, 0.848, "Pointwise coverage (%)", fontsize=7.0, color=BLACK, rotation=90, ha="center", va="center")

    # ---------------- Panel a (lower): Compact record-level display ----------------
    h_rest = int(rl["one_curve_H_relaxed"]["restored"])
    n_fail = rl["n_records"] - rl["one_curve_frozen"]["n"]
    fig.text(
        0.068, 0.696,
        f"Record-level summary (relaxing H restores {h_rest} of {n_fail} failures)",
        fontsize=6.3, fontweight="bold", color=BLACK, ha="left", va="bottom",
    )
    rec_rows = [
        ("Pointwise (\u00b1e)", rl["pointwise_coverage"] * 100.0, None, BLUE, "o", BLUE, "normal"),
        ("1 curve, frozen (e, H)", rl["one_curve_frozen"]["share"] * 100.0,
         (rl["one_curve_frozen"]["lo"] * 100.0, rl["one_curve_frozen"]["hi"] * 100.0), BLUE, "o", BLUE, "bold"),
        ("1 curve, tol. \u00d72", rl["one_curve_tolerance_x2"]["share"] * 100.0, None, BLUE, "o", "white", "normal"),
        ("Whole record (\u22643%)", rl["whole_record_admitted"]["share"] * 100.0, None, DARK_GREY, "s", DARK_GREY, "normal"),
        ("External 1 curve", rl["external_one_curve_frozen"]["share"] * 100.0,
         (rl["external_one_curve_frozen"]["lo"] * 100.0, rl["external_one_curve_frozen"]["hi"] * 100.0), TEAL, "D", "white", "normal"),
    ]
    yr = np.arange(len(rec_rows), dtype=float)
    for idx, (_lbl, val, ci, col, mk, mfc, fw) in enumerate(rec_rows):
        ax_a_rec.plot([0.0, 100.0], [idx, idx], color=GREY_PALE, lw=0.55, zorder=0.5)
        if ci is None:
            ax_a_rec.barh(idx, val, height=0.46, color=col, alpha=0.22, edgecolor="none", zorder=1)
        else:
            ax_a_rec.plot([ci[0], ci[1]], [idx, idx], color=col, lw=1.25, zorder=3)
        ax_a_rec.plot([val], [idx], marker=mk, ms=3.9, color=col, markerfacecolor=mfc, markeredgewidth=1.0, zorder=4)
        ax_a_rec.text(127.5, idx, f"{val:.1f}%", fontsize=6.2, color=col, fontweight=fw, ha="right", va="center")

    ax_a_rec.invert_yaxis()
    ax_a_rec.set_xlim(0.0, 129.0)
    ax_a_rec.set_ylim(len(rec_rows) - 0.42, -0.52)
    ax_a_rec.set_xticks([0, 50, 100])
    ax_a_rec.set_yticks(yr)
    ax_a_rec.set_yticklabels([r[0] for r in rec_rows], fontsize=6.2)
    for tick_lbl, rspec in zip(ax_a_rec.get_yticklabels(), rec_rows):
        if rspec[6] == "bold":
            tick_lbl.set_fontweight("bold")
            tick_lbl.set_color(BLUE)
    ax_a_rec.set_xlabel("Share (%)", fontsize=6.8)

    # ---------------- Panel b: Synthetic known truth (decisions & false answers) ----------------
    pt_err_near = tex_to_float(kt["TruthPtWrongCapNear"])
    pt_err_far = tex_to_float(kt["TruthPtWrongCapFar"])
    cert_err = tex_to_float(kt["TruthCertWrongCap"])
    cert_wrong_str = clean_tex(kt["TruthCertWrongCap"])
    cert_dec_near = clean_tex(kt["TruthCertDecCapNear"])
    cert_dec_far = clean_tex(kt["TruthCertDecCapFar"])
    cert_total = clean_tex(kt["TruthCertDecisionsCap"])
    cov_cap = clean_tex(kt["TruthCovCapTen"])
    cap_n = clean_tex(kt["TruthCapN"])

    xg = np.array([0.0, 1.0])
    w = 0.24

    ax_b.bar(xg - 0.16, [pt_err_near, pt_err_far], width=w, color=RED, edgecolor="none", zorder=3)
    ax_b.plot(xg + 0.17, [cert_err + 0.16, cert_err + 0.16], "o", color=BLUE, ms=4.5, zorder=4)

    ax_b.text(xg[0] - 0.16, pt_err_near + 0.32, clean_tex(kt["TruthPtWrongCapNear"]),
              fontsize=6.4, color=RED, fontweight="bold", ha="center", va="bottom")
    ax_b.text(xg[1] - 0.16, pt_err_far + 0.32, clean_tex(kt["TruthPtWrongCapFar"]),
              fontsize=6.4, color=RED, fontweight="bold", ha="center", va="bottom")

    ax_b.text(xg[0] + 0.20, 0.62, f"{cert_wrong_str}% ({cert_dec_near}\ndecided)",
              fontsize=6.4, color=BLUE, fontweight="bold", ha="center", va="bottom")
    ax_b.text(xg[1] + 0.20, 0.62, f"{cert_wrong_str}% ({cert_dec_far}\ndecided)",
              fontsize=6.4, color=BLUE, fontweight="bold", ha="center", va="bottom")

    ax_b.plot([-0.32], [10.3], "o", color=BLUE, ms=4.2, zorder=4)
    ax_b.text(-0.23, 10.3, f"Certified: {cert_wrong_str} / {cert_total} wrong",
              fontsize=6.5, fontweight="bold", color=BLUE, ha="left", va="center")
    ax_b.text(-0.23, 9.22, f"Selectivity coverage {cov_cap} (n = {cap_n})",
              fontsize=6.4, color=GREY, ha="left", va="center")
    ax_b.add_patch(Rectangle((-0.36, 7.95), 0.08, 0.42, facecolor=RED, edgecolor="none", zorder=3))
    ax_b.text(-0.23, 8.16, "Best-fit model (true family left out)",
              fontsize=6.4, color=RED, ha="left", va="center")

    ax_b.set_xlim(-0.44, 1.56)
    ax_b.set_ylim(0.0, 11.2)
    ax_b.set_xticks(xg)
    ax_b.set_yticks([0, 2, 4, 6, 8, 10])
    ax_b.set_xticklabels(["1.25\u00d7 threshold", "2\u00d7 threshold"])
    ax_b.set_xlabel("Known-truth threshold distance")
    ax_b.set_ylabel("Wrong among decided (%)")

    # ---------------- Panel c: Measured binary mixtures in-window vs outside ----------------
    st_in = mix["strata"]["in_window"]
    st_out = mix["strata"]["extrapolated"]
    pairs = mix["per_gas_pair"]

    x_in, x_out = 0.0, 1.0

    for gobj in pairs.values():
        ax_c.plot(
            [x_in, x_out],
            [gobj["cov10_in"] * 100.0, gobj["cov10_ext"] * 100.0],
            color=GREY_LIGHT, lw=0.65, alpha=0.85, zorder=1,
        )

    def plot_ci(xpos, val, ci, color, marker, mfc, label_txt, dx, dy, ha):
        yv = val * 100.0
        lo, hi = ci[0] * 100.0, ci[1] * 100.0
        ax_c.plot([xpos, xpos], [lo, hi], color=color, lw=1.25, zorder=4)
        ax_c.plot([xpos], [yv], marker=marker, ms=4.8, color=color,
                  markerfacecolor=mfc, markeredgewidth=1.1, zorder=5)
        ax_c.text(xpos + dx, yv + dy, label_txt, fontsize=6.3, color=color, ha=ha, va="center",
                  fontweight="bold" if mfc == BLUE else "normal")

    plot_ci(x_in - 0.05, st_in["cov1000"], st_in["cov1000_ci"], BLUE, "D", "white",
            f"\u03ba = 1000 ({nums['MixInCovThou']})", -0.08, 1.8, "right")
    plot_ci(x_out + 0.06, st_out["cov1000"], st_out["cov1000_ci"], BLUE, "D", "white",
            nums["MixExtCovThou"], 0.08, 1.8, "left")

    plot_ci(x_in + 0.04, st_in["cov10"], st_in["cov10_ci"], BLUE, "o", BLUE,
            f"\u03ba = 10 ({nums['MixInCovTen']})", -0.16, -1.8, "right")
    plot_ci(x_out - 0.04, st_out["cov10"], st_out["cov10_ci"], BLUE, "o", BLUE,
            nums["MixExtCovTen"], 0.15, -1.8, "left")

    y_ens_in = st_in["cov_ens"] * 100.0
    y_ens_out = st_out["cov_ens"] * 100.0
    ax_c.plot([x_in, x_out], [y_ens_in, y_ens_out], "--s", color=ORANGE, lw=1.1, ms=4.0, zorder=4)
    ax_c.text(x_in - 0.08, y_ens_in, f"Ens. ({nums['MixInCovEns']})", fontsize=6.3, color=ORANGE, ha="right", va="center")
    ax_c.text(x_out + 0.08, y_ens_out, nums["MixExtCovEns"], fontsize=6.3, color=ORANGE, ha="left", va="center")

    ax_c.text(
        0.30, 105.0,
        f"Within-pair gap: {nums['MixGapTen']} pp (95% CI {nums['MixGapTenLo']} to {nums['MixGapTenHi']})",
        fontsize=6.2, color=BLACK, ha="center", va="top",
    )

    ax_c.set_xlim(-1.00, 1.54)
    ax_c.set_ylim(0.0, 109.0)
    ax_c.set_xticks([x_in, x_out])
    ax_c.set_xticklabels([
        f"Inside windows\n(n = {nums['MixInN']})",
        f"Outside windows\n(n = {nums['MixExtN']})",
    ])
    ax_c.set_ylabel("Selectivity coverage (%)")

    # ---------------- Panel d: Publication-disjoint held-out benchmark dot plot ----------------
    in_pts = int(dec["strata"]["inside_window"]["points"])
    in_chk = int(dec["strata"]["inside_window"]["crossfit"]["C_L k10"]["checks"])
    in_ens_chk = int(dec["strata"]["inside_window"]["crossfit"]["ensemble + margin"]["checks"])
    out_pts = int(dec["strata"]["outside_window"]["points"])
    out_chk = int(dec["strata"]["outside_window"]["crossfit"]["C_L k10"]["checks"])
    out_ens_chk = int(dec["strata"]["outside_window"]["crossfit"]["ensemble + margin"]["checks"])

    rows_spec = [
        ("C_L k10", BLUE, "o", BLUE, [("C", False), ("L", True), (" (\u03ba = 10)", False)], None, "bold"),
        ("C_L k10 on ensemble subset", BLUE, "o", "white", [("C", False), ("L", True), (" on ensemble's checks", False)], f"({in_ens_chk:,} and {out_ens_chk:,} checks)", "normal"),
        ("best fit + margin", RED, "D", "white", [("Best fit, margin from", False)], "other publications", "normal"),
        ("ensemble + margin", ORANGE, "s", "white", [("Ensemble, margin from", False)], "other publications", "normal"),
    ]
    y_rows = np.arange(len(rows_spec), dtype=float)

    col_configs = [
        (ax_d_in, "inside_window", (-0.40, 12.2), [0, 3, 6, 9], 9.2, 11.9),
        (ax_d_out, "outside_window", (-0.60, 18.2), [0, 5, 10, 15], 13.8, 17.8),
    ]

    for ax_sub, s_key, xlims, xticks, guide_end, x_dec in col_configs:
        sdata = dec["strata"][s_key]["crossfit"]
        err_cl = sdata["C_L k10"]["error"] * 100.0
        ax_sub.plot([err_cl, err_cl], [-0.28, len(rows_spec) - 0.72], color=GREY_LIGHT, ls=":", lw=0.75, zorder=1)

        for idx, (m_key, col, mk, mfc, _parts, _line2, fw) in enumerate(rows_spec):
            entry = sdata[m_key]
            xv = entry["error"] * 100.0
            lo, hi = entry["error_ci"][0] * 100.0, entry["error_ci"][1] * 100.0
            dec_pct = f"{entry['decided'] * 100.0:.0f}%"

            ax_sub.plot([0.0, guide_end], [idx, idx], color=GREY_PALE, lw=0.55, zorder=0.5)
            ax_sub.plot([lo, hi], [idx, idx], color=col, lw=1.25, zorder=3)
            ax_sub.plot(
                [xv], [idx], marker=mk, ms=4.5, color=col,
                markerfacecolor=mfc, markeredgewidth=1.1, zorder=4,
            )
            ax_sub.text(
                x_dec, idx, dec_pct, fontsize=6.2,
                color=BLUE if idx == 0 else DARK_GREY,
                fontweight=fw, ha="right", va="center",
            )

        ax_sub.text(x_dec, -0.58, "Decided", fontsize=6.1, color=DARK_GREY, ha="right", va="center")
        ax_sub.invert_yaxis()
        ax_sub.set_xlim(*xlims)
        ax_sub.set_ylim(len(rows_spec) - 0.42, -0.92)
        ax_sub.set_xticks(xticks)
        ax_sub.set_yticks(y_rows)
        ax_sub.set_yticklabels([""] * len(rows_spec))

    ax_d_out.tick_params(left=True, labelleft=False)

    fig.text(
        0.562, 0.468,
        f"Inside windows\n({in_pts:,} points, {in_chk:,} checks)",
        fontsize=6.2, fontweight="bold", color=BLACK, ha="left", va="bottom", linespacing=1.14,
    )
    fig.text(
        0.780, 0.468,
        f"Outside windows\n({out_pts:,} points, {out_chk:,} checks)",
        fontsize=6.2, fontweight="bold", color=BLACK, ha="left", va="bottom", linespacing=1.14,
    )

    # ---------------- Panel e (left): False share of yes calls by tau ----------------
    yn = dec["yes_no_by_tau"]
    taus = [str(t) for t in dec["thresholds"]]
    xt = np.arange(len(taus), dtype=float)
    bw = 0.24

    fs_cl = np.array([yn[t]["cl"]["false_share_yes"] * 100.0 for t in taus])
    fs_cb = np.array([yn[t]["cb"]["false_share_yes"] * 100.0 for t in taus])
    fs_ce = np.array([yn[t]["ce"]["false_share_yes"] * 100.0 for t in taus])
    yes_cl = [int(yn[t]["cl"]["yes"]) for t in taus]

    ax_e_left.bar(xt - bw, fs_cl, width=bw * 0.90, color=BLUE, edgecolor="none", zorder=3)
    ax_e_left.bar(xt, fs_cb, width=bw * 0.90, color=RED, edgecolor="none", alpha=0.88, zorder=3)
    ax_e_left.bar(xt + bw, fs_ce, width=bw * 0.90, color=ORANGE, edgecolor="none", alpha=0.90, zorder=3)

    for i, n_yes in enumerate(yes_cl):
        y_top_bar = float(max(fs_cl[i], fs_cb[i], fs_ce[i]))
        ax_e_left.text(
            xt[i], y_top_bar + 2.2, f"{n_yes:,}",
            fontsize=6.1, fontweight="bold", color=BLUE, ha="center", va="bottom",
        )

    # Method bar legend in open upper-left whitespace of ax_e_left
    ax_e_left.add_patch(Rectangle((-0.44, 77.5), 0.18, 5.2, facecolor=BLUE, edgecolor="none", zorder=4))
    ax_e_left.add_patch(Rectangle((-0.44, 65.5), 0.18, 5.2, facecolor=RED, alpha=0.88, edgecolor="none", zorder=4))
    ax_e_left.text(-0.20, 68.1, "Best fit + margin", fontsize=6.1, color=RED, ha="left", va="center")
    ax_e_left.add_patch(Rectangle((-0.44, 53.5), 0.18, 5.2, facecolor=ORANGE, alpha=0.90, edgecolor="none", zorder=4))
    ax_e_left.text(-0.20, 56.1, "Ensemble + margin (common)", fontsize=6.1, color=ORANGE, ha="left", va="center")

    ax_e_left.set_xlim(-0.55, len(taus) - 0.42)
    ax_e_left.set_ylim(0.0, 108.0)
    ax_e_left.set_xticks(xt)
    ax_e_left.set_xticklabels(taus)
    ax_e_left.set_yticks([0, 25, 50, 75, 100])
    ax_e_left.set_xlabel("Selectivity threshold, \u03c4")
    ax_e_left.set_ylabel("False share of yes (%)")

    # ---------------- Panel e (right): Outcomes among measured positives by tau ----------------
    pbt = dec["positives_by_tau"]
    pos_counts = [int(pbt[t]["all_checks"]["cl"]["positives"]) for t in taus]

    def get_pos_shares(method_block: dict) -> tuple:
        tot = float(method_block["positives"])
        rec = float(method_block["recovered"]) / tot * 100.0
        und = float(method_block["undetermined"]) / tot * 100.0
        dis = float(method_block["discarded"]) / tot * 100.0
        return rec, und, dis

    DIS_COL = "#262d35"
    UND_COL = "#e7edf3"

    for i, t in enumerate(taus):
        m_specs = [
            (xt[i] - bw, pbt[t]["all_checks"]["cl"], BLUE),
            (xt[i], pbt[t]["all_checks"]["cb"], RED),
            (xt[i] + bw, pbt[t]["ensemble_common"]["ce"], ORANGE),
        ]
        for xpos, mblk, mcol in m_specs:
            rec, und, dis = get_pos_shares(mblk)
            ax_e_right.bar(
                xpos, rec, bottom=0.0, width=bw * 0.88,
                color=mcol, alpha=0.90, edgecolor="none", zorder=3,
            )
            ax_e_right.bar(
                xpos, und, bottom=rec, width=bw * 0.88,
                color=UND_COL, edgecolor=mcol, linewidth=0.35, zorder=2.5,
            )
            ax_e_right.bar(
                xpos, dis, bottom=rec + und, width=bw * 0.88,
                color=DIS_COL, edgecolor="white", linewidth=0.25, zorder=3.5,
            )
        ax_e_right.text(
            xt[i], 102.0, f"{pos_counts[i]:,}",
            fontsize=6.1, color=DARK_GREY, ha="center", va="bottom",
        )

    ax_e_right.set_xlim(-0.55, len(taus) - 0.42)
    ax_e_right.set_ylim(0.0, 114.0)
    ax_e_right.set_xticks(xt)
    ax_e_right.set_xticklabels(taus)
    ax_e_right.set_yticks([0, 25, 50, 75, 100])
    ax_e_right.set_xlabel("Selectivity threshold, \u03c4")
    ax_e_right.set_ylabel("Measured positives (%)")

    # Key strip above ax_e_right for positive outcomes
    ax_er_key = fig.add_axes([0.558, 0.192, 0.420, 0.017])
    ax_er_key.set_xlim(0.0, 1.0)
    ax_er_key.set_ylim(0.0, 1.0)
    ax_er_key.axis("off")
    ax_er_key.add_patch(Rectangle((0.000, 0.18), 0.014, 0.64, facecolor=BLUE, edgecolor="none"))
    ax_er_key.add_patch(Rectangle((0.015, 0.18), 0.014, 0.64, facecolor=RED, edgecolor="none"))
    ax_er_key.add_patch(Rectangle((0.030, 0.18), 0.014, 0.64, facecolor=ORANGE, edgecolor="none"))
    ax_er_key.text(0.054, 0.50, "Recovered (yes)", fontsize=6.1, color=BLACK, ha="left", va="center")
    ax_er_key.add_patch(Rectangle((0.37, 0.18), 0.032, 0.64, facecolor=UND_COL, edgecolor=DARK_GREY, linewidth=0.45))
    ax_er_key.text(0.412, 0.50, "Undetermined", fontsize=6.1, color=BLACK, ha="left", va="center")
    ax_er_key.add_patch(Rectangle((0.69, 0.18), 0.032, 0.64, facecolor=DIS_COL, edgecolor="none"))
    ax_er_key.text(0.732, 0.50, "Discarded (no)", fontsize=6.1, color=BLACK, ha="left", va="center")

    # Render once to get exact row y-positions and x-label baselines
    fig.set_dpi(300)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    # Place C_L text with >= 6.0 pt subscript in ax_e_left notes
    x_el_note, y_el_note = fig.transFigure.inverted().transform(ax_e_left.transData.transform((-0.44, 94.5)))
    place_inline_parts(
        fig, x_el_note, y_el_note,
        [("Counts: C", False), ("L", True), (f" yes calls ({nums['BenchCLYes']} total, {nums['BenchCLFalseYesShare']} false)", False)],
        fontsize=6.1, subsize=6.0, color=BLUE, fontweight="bold", align="left", va="bottom",
    )
    x_el_leg, y_el_leg = fig.transFigure.inverted().transform(ax_e_left.transData.transform((-0.20, 77.6)))
    place_inline_parts(
        fig, x_el_leg, y_el_leg,
        [("C", False), ("L", True), (" (\u03ba = 10, no margin)", False)],
        fontsize=6.1, subsize=6.0, color=BLUE, fontweight="bold", align="left", va="bottom",
    )

    # Place right-aligned method row labels to the left of ax_d_in with >= 6.0 pt subscripts
    x_lbl_right = ax_d_in.get_position().x0 - 0.012
    for idx, (_m_key, col, _mk, _mfc, parts, line2, fw) in enumerate(rows_spec):
        _, y_px = ax_d_in.transData.transform((0.0, float(idx)))
        _, y_fig = fig.transFigure.inverted().transform((0.0, y_px))
        if line2 is None:
            y_base = y_fig - (2.1 / 72.0) / fig.get_figheight()
            place_inline_parts(
                fig, x_lbl_right, y_base, parts,
                fontsize=6.3, subsize=6.0, color=col, fontweight=fw, align="right", va="bottom",
            )
        else:
            dy_half = (3.3 / 72.0) / fig.get_figheight()
            place_inline_parts(
                fig, x_lbl_right, y_fig + 0.14 * dy_half, parts,
                fontsize=6.2, subsize=6.0, color=col, fontweight=fw, align="right", va="bottom",
            )
            fig.text(
                x_lbl_right, y_fig - 0.14 * dy_half, line2,
                fontsize=6.2, color=col, fontweight=fw, ha="right", va="top",
            )

    xc_a = ax_a_bot.get_position().x0 + 0.5 * ax_a_bot.get_position().width
    place_inline_parts(
        fig, xc_a, 0.720,
        [("Extrapolation ratio, r / P", False), ("cut", True)],
        fontsize=7.0, subsize=6.1, color=BLACK, align="center", va="bottom",
    )

    xc_d = 0.5 * (ax_d_in.get_position().x0 + ax_d_out.get_position().x1)
    fig.text(xc_d, 0.272, "Wrong among decided (%)", fontsize=7.0, color=BLACK, ha="center", va="bottom")

    save_figure(fig, "fig2")


if __name__ == "__main__":
    main()

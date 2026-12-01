# Paper data: Bounds on what tabulated isotherms certify for adsorptive separation screening

This folder holds the materials behind the preprint ([main text](../docs/assets/paper.pdf), [Supplementary Information](../docs/assets/supplementary.pdf)).

| Path | Contents |
|---|---|
| `generated/numbers_nce.json`, `generated/numbers_nce.tex` | The computed numbers printed in the main text and the Supplementary Information, as LaTeX macros (name and printed value); method constants such as thresholds are typed in the text |
| `generated/numbers_r48.tex` | Macros of the core campaign (admission, held-out points, synthetic truth, real pairs, measured mixtures), many of which the preprint prints |
| `figdata/` | Figure source data: the values plotted in each figure; field descriptions in `figdata/README.md` |
| `scripts/` | Figure scripts (`fig1.py` to `fig5.py`, shared style in `figstyle.py`) |
| `figures/` | The figures as printed (PDF and 300 dpi PNG) |
| `results/` | The result files from which the numbers, tables and figure data are computed (JSON) |

Figure numbering: `fig1` to `fig3` are Figures 1 to 3 of the paper, `fig5` is Figure 4, and `fig4` is Supplementary Figure 1.

## Regenerating the figures

```bash
python -m pip install numpy matplotlib
python nce/scripts/fig1.py      # writes nce/figures/fig1.pdf and fig1.png
```

The scripts read only `figdata/` and `generated/numbers_nce.json`. They use the Calibri typeface when its font files are placed in `nce/fonts/` (not distributed); otherwise matplotlib substitutes a default sans-serif face, which changes text widths slightly.

## Result files

Units are bar for pressure and mmol/g for loading; fields named `lnS` hold natural logarithms of the IAST selectivity. The main record-level files are:

| File | Contents |
|---|---|
| `e4_pairs.json`, `e4_rows.json` | Matched pure-gas record pairs and the certified selectivity intervals of the 1,930 evaluated pairs |
| `e2_heldout_v2.json`, `e2_summary.json` | Held-out extrapolation test on admitted ISODB records |
| `e3_truth_v2.json` | Synthetic known-truth test |
| `e10_mixture.json`, `e10_summary.json`, `e11_mix.json` | Measured binary equilibrium points with certified intervals (Langmuir-site class and dual-site set) |
| `nce_d12_benchmark.json` | Publication-disjoint threshold-check benchmark |
| `nce_rank_ambient*.json`, `nce_d12_rank_*.json`, `nce_d16_rank_feasible.json`, `nce_d17_material_flow.json` | Ambient ranking analyses |
| `nce_ext_test.json`, `nce_ext_report*.json` | Held-out test on records extracted from open-access publications outside ISODB (source DOIs in the file) |
| `nce_d14_replay*.json` | Measurement-choice replay on archived mixtures (`nce_d14_replay_cut_tables.json`: calls from the cut tables) |
| `nce_replay_*.json`, `nce_source_check.json` | Replay of the archived CO₂/CH₄ ranking of Iacomi and Llewellyn |

The other files hold the sensitivity analyses and diagnostics reported in the Supplementary Information. Compiled envelope tables for 411 ISODB records are in [`../docs/explorer/data/`](../docs/explorer/data/).

## Data sources

Pure-gas and binary mixture isotherms come from the NIST/ARPA-E Database of Novel and Emerging Adsorbent Materials (ISODB); records are identified by their ISODB filenames and source DOIs. External test records were extracted from open-access publications and data deposits, identified by DOI. The archive of Iacomi and Llewellyn is not included; the replay files hold values recomputed from it and from ISODB, and the archive is available from its public release. These data retain their upstream terms; see [NOTICE.md](../NOTICE.md).

The certification library and baseline implementations are the `isocert` package in [`../src/isocert/`](../src/isocert/). The analysis scripts that compute `results/` from ISODB and the other sources are not part of this release; they are available from the corresponding author on request, as is the time-stamped analysis log.

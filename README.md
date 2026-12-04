<div align="center">

# Bounds on what tabulated isotherms certify for adsorptive separation screening

<p><a href="mailto:zijia.wang@said.oxford.edu">Zijia Wang</a><sup>1</sup>, <a href="mailto:haoliang.hong@eng.ox.ac.uk">Haoliang Hong</a><sup>1</sup>, <a href="mailto:lixuhui25@mails.ucas.ac.cn">Xuhui Li</a><sup>2</sup>, <a href="mailto:j.bai22@imperial.ac.uk">Jingyang Bai</a><sup>3</sup>, <a href="mailto:binjian.nie@eng.ox.ac.uk">Binjian Nie</a><sup>1,∗</sup></p>

<sup>1</sup>University of Oxford, United Kingdom · <sup>2</sup>University of Chinese Academy of Sciences, China · <sup>3</sup>Imperial College London, United Kingdom<br>
<sup>∗</sup>Corresponding author: [binjian.nie@eng.ox.ac.uk](mailto:binjian.nie@eng.ox.ac.uk)

<details><summary>Author contact</summary>

Zijia Wang: [zijia.wang@said.oxford.edu](mailto:zijia.wang@said.oxford.edu)

Haoliang Hong: [haoliang.hong@eng.ox.ac.uk](mailto:haoliang.hong@eng.ox.ac.uk)

Xuhui Li: [lixuhui25@mails.ucas.ac.cn](mailto:lixuhui25@mails.ucas.ac.cn)

Jingyang Bai: [j.bai22@imperial.ac.uk](mailto:j.bai22@imperial.ac.uk)

Binjian Nie: [binjian.nie@eng.ox.ac.uk](mailto:binjian.nie@eng.ox.ac.uk)

</details>

[Preprint](docs/assets/paper.pdf) · [Supplementary Information](docs/assets/supplementary.pdf) · [Project page](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/) · [Interactive workbench](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/) · [Paper data](nce/) · [Earlier version](#earlier-version) · [BibTeX](#citation)

</div>

Isotherm fits that agree on the measured points can disagree on a mixture selectivity decision. This repository holds the preprint, the Python package that computes certified IAST selectivity intervals from pure-gas isotherm tables, the browser workbench, and the figure data, numbers and result files of the paper.

![Animated schematic in six scenes: flue gas meets zeolite 13X, holding CO₂ while N₂ passes, asking if selectivity S reaches 300; loading charts show data up to 1 bar; an arrow shows IAST reading N₂ at 45.85 bar; fitted models give S from 217 to 2,018; certified 1 bar bounds span 179 to 15,481 (undetermined); 10 bar data narrow S to 423 to 2,801 (certified yes).](docs/media/hero.gif?v=20261204-1)

<sub>The idea in twenty seconds. This schematic drawing shows how tabulated pure gas isotherms bound mixture selectivity, with every number taken from the paper's zeolite 13X example (NIST ISODB records of CO₂ and N₂ at 298 K), chosen for illustration.</sub>

![Figure 1 of the paper: on zeolite 13X, within-tolerance fits of the N2 table up to 1 bar fan out above 1 bar; 24 fit pairs give CO2/N2 selectivities of 217 to 2,018, the 1 bar tables certify 179 to 15,481 (S at least 300 undetermined) and the 10 bar tables certify 423 to 2,801 (certified yes); across 1,930 published pairs IAST can read the weaker gas above its last measured pressure in 59% of pairs](docs/assets/fig1.png)

<sub>Figure 1 of the paper. CO₂ and N₂ on zeolite 13X at 298 K, 1 bar and 15:85 feed ([source record](https://doi.org/10.1016/j.micromeso.2015.05.044)), chosen for illustration. Intervals assume binary pressure-based IAST, the Langmuir-site class, the stated tolerance and a Henry bound H = 10 K_min.</sub>

## Abstract

Adsorbent screening for energy-intensive gas separations pairs pure-gas tables because binary mixture data are scarce. Ideal adsorbed solution theory (IAST) integrates each pure-gas isotherm from zero pressure and often reads weaker-adsorbing gases above measured pressures, so fits agreeing on measured points can disagree on selectivity decisions. Here we compute certified IAST intervals over all Langmuir-site isotherms within stated tolerance and Henry-constant bounds, giving selectivity-threshold checks yes, no or undetermined calls. Intervals cover 60% of measured mixture points. Tested retrospectively with margins transferred between separate publication sets, they decide most checks, and 5.3% of decided checks disagree with archived labels, fewer than margin-transferred best fits. The difference from a widened ensemble of fits remains unresolved, and errors concentrate in yes calls. Ambient screens yield shortlists, leaving many matched materials unevaluated and most top-ranked orders undetermined. Screens can separate decisions the tables support from checks they leave undetermined.

## Main results

For each pure-gas table, the Langmuir-site class C_L contains every nonnegative mixture of local Langmuir sites that fits the measured points within a full-scale tolerance ε and obeys a Henry bound H = κ·K_min. Optimising binary IAST over this class gives a certified interval [S⁻, S⁺] and a three-valued check S ≥ τ: certified yes, certified no, or undetermined.

- **Where IAST reads the tables.** Among 1,486 pairs with S⁻ > 1, IAST can read the weaker gas above its last measured pressure in 72% and must in 64%.
- **Held-out points and known truth.** On 607 admitted test records measured up to 10 bar, bands computed from a low-pressure prefix cover 97.0% of held-out loadings pointwise, and one C_L curve fits all hidden points in 75.5% of records. On 670 synthetic tasks within the Henry bound (κ = 10), C_L makes 0 wrong calls among 1,592 decided calls.
- **Measured mixtures.** Intervals cover 60% of 2,512 measured binary equilibrium points, against 24% for an ensemble of fits.
- **Threshold decisions.** Under retrospective, publication-disjoint margin transfer (an analysis added after the first results), C_L decides 81% of 14,550 checks, and 5.3% of decided checks disagree with archived labels. Against margin-transferred best fits, the paired difference is −2.6 points (95% interval −5.4 to −0.3); against a widened ensemble on 13,065 common checks it is −0.7 points (−1.7 to 0.2), unresolved. Errors concentrate in yes calls: 13.0% of yes calls and 1.9% of no calls are false.
- **Material rankings.** Ambient screens (293 to 313 K, 1 bar) narrow evaluated materials to short contender lists while many matched materials stay unevaluated. For CO₂/N₂, of 424 matched materials, 153 are evaluated and 25 remain in contention at κ = 10. Across 11 gas pairs, 73 of 495 pairwise orders among top-10 leaders are certified.
- **Measurement heuristics.** Two analytical laws bound extrapolation above and below the measured window. A candidate measurement-choice heuristic, replayed on archived mixtures, gained 28.9 correct calls per 100 scorable checks over the opposite choice but missed its stated limit on false discards (3.3 extra per 100; limit 2).

**Scope.** Every certified interval assumes pressure-based binary IAST, the Langmuir-site class, the stated tolerance and H = κ·K_min, evaluated as a numerical enclosure. Pure-gas data do not bound adsorbed-phase non-ideality. The Henry bound κ = 10 is an explicit assumption below the lowest measured pressure, and every call reports its critical multiplier κ⋆. Above 10 bar, held-out coverage drops to 84.2%, with misses concentrated in records reported as excess uptake. Ambient rankings concern equilibrium selectivity at the stated conditions, not pressure-swing or vacuum-swing process performance. See the [preprint](docs/assets/paper.pdf) for the full scope.

## Interactive workbench

[![Screen recording of running a selectivity check over real records, filtering the undetermined materials, inspecting one and exporting the calls](docs/media/screen-materials.gif?v=20261109-1)](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/media/screen-materials.mp4)

The [workbench](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/) runs the online stage in the browser: lookups in envelope tables that the Python package compiled offline from 411 NIST ISODB records, and binary IAST on those tables. Compiled tables are outer bounds, so their intervals can be slightly wider than the direct solves reported in the paper (for the zeolite 13X example, 178 to 15,497 in the workbench versus 179 to 15,481 in the paper). Answers are relative to IAST, the Langmuir-site class, the tolerance and the chosen Henry bound; they are not predictions for real mixtures.

| View | What you do | What you see |
|---|---|---|
| [Screen materials](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/#screen) · [Video](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/media/screen-materials.mp4) | Set mixture, pressure, composition, target and Henry bound; inspect and export | Which record pairs are certified yes, certified no or undetermined, and which a best fit would pass without certification |
| [Trust an extrapolation](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/#extrapolate) · [Video](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/media/trust-extrapolation.mp4) | Compare fits with the certified band on a record whose upper 90% is hidden, then reveal it | How far one isotherm supports conclusions beyond its last point, including a record where the band misses |
| [Add measurements](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/#measure) · [Video](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/media/plan-measurement.mp4) | Add the real points above 1 bar for either gas to an undetermined check | How the certified interval responds; the suggested measurement is a heuristic, and in the paper's replay a related rule missed its stated limit on false discards |

In the recorded check (CO₂/N₂, 1 bar, 15% CO₂, S ≥ 50), a best-fit screen shortlists 33 of 90 real pairs, and 14 of those are not certified yes.

## Installation

The implementation requires **Python 3.10+, NumPy and SciPy** (HiGHS linear programming). No GPU is required.

```bash
git clone https://github.com/OliverDOU776/What-Do-Tabulated-Isotherms-Certify-.git
cd What-Do-Tabulated-Isotherms-Certify-
python -m venv .venv
source .venv/bin/activate
python -m pip install .
python examples/quickstart.py
```

## Usage

```python
from isocert import Record, interval, decide, critical_cap, next_measurement

co2 = Record(p_co2, q_co2)                 # pressures (bar) and loadings (mmol/g) of one table
n2 = Record(p_n2, q_n2)

iv = interval(co2, n2, P=1.0, y=0.15)      # certified [S-, S+] at 1 bar, 15% CO2
print(iv.S_lo, iv.S_hi)
print(decide(co2, n2, P=1.0, y=0.15, tau=50))            # 'YES' | 'NO' | 'UNDETERMINED'
print(critical_cap(co2, n2, P=1.0, y=0.15, tau=50))      # largest Henry-bound multiplier keeping the call
print(next_measurement(co2, n2, P=1.0, y=0.15, top=3))   # heuristic: which gas, which pressure
```

`Record` computes the misfit floor of the table and admits it if the floor is at most 3% of full scale (`record.admitted`). By default it sets the tolerance to max(3 × misfit floor, 1%) of full scale and the Henry bound to κ = 10 times the smallest Henry constant consistent with the table, as in the paper; `eps`, `kappa`, `H` and `kernel='hinge'` override the defaults. Any consistent pressure and loading units work. `record.band(pressures)` returns the certified loading band.

Compile once, then query by lookup; a compiled table is a small JSON file that needs no solver:

```python
table_a, table_b = co2.compile(), n2.compile()
table_a.save('co2.table.json')
print(interval(table_a, table_b, P=0.5, y=0.1))
```

```bash
python examples/certify_isodb_pair.py RECORD_A RECORD_B --P 1 --y 0.15 --target 50   # two NIST ISODB filenames
python examples/compile_and_screen.py RECORDS_DIR --gas-a "Carbon Dioxide" --gas-b Nitrogen --target 50
```

`isocert.baselines` provides what current practice reports for comparison: least-squares fits of six families and the dual-site parameter set.

## Paper data

[`nce/`](nce/) holds the materials behind the preprint: figure scripts, figure source data, the computed numbers printed in the paper and the result files they come from. See [nce/README.md](nce/README.md).

## Reproducibility

```bash
python -m pip install '.[test]'
python -m pytest -q
node --test tests/test_explorer.mjs
```

The Python tests check, on isotherms whose site affinities lie on no solver grid, that envelopes contain the generating isotherm, that intervals contain the true selectivity and calls never contradict it, that the extrapolation-horizon witness bounds the lower envelope, that classes are nested, and that compiled tables are outer bounds that survive a JSON round trip. The Node test checks that the browser engine reproduces the Python engine on the stored tables. On the zeolite 13X example of Figure 1, direct solves of the package agree with the paper's intervals to within 0.1%.

The explorer data and the recordings are regenerated by the scripts described in [docs/media/README.md](docs/media/README.md). The repository provides functional code and compact derived results, without internal run logs or research administration records. The explorer covers a sample of records; it does not reproduce the complete paper campaign.

| Directory | Contents |
|---|---|
| `src/isocert/` | Envelope solver with continuum certificate, compiled tables, IAST on envelopes, record interface, baselines, ISODB reader |
| `examples/` | Quickstart, certifying two ISODB records, compiling and screening a folder |
| `scripts/` | Explorer data build and UI recording and encoding |
| `tests/` | Functional checks of the Python engine and of the browser engine |
| `docs/` | GitHub Pages source: project page, interactive workbench, preprint, figures and videos |
| `nce/` | Figure scripts, figure source data, generated numbers and result files of the preprint |
| `earlier_version/` | Result tables of the earlier version |

The tests have finite coverage. Certificates hold up to double-precision rounding; verified interval arithmetic is not used. Certified calls do not establish experimental IAST accuracy or physical validity for real mixtures. See the preprint for the full model and evaluation scope.

## Earlier version

An earlier version of this study, titled “What Do Tabulated Isotherms Certify? Sharp Certain Answers to Mixture-Adsorption Screening Queries”, is available as a [PDF](docs/assets/earlier-version.pdf), with its result tables in [`earlier_version/evidence`](earlier_version/evidence). The preprint is a substantially revised and extended version and supersedes it.

## Citation

```bibtex
@misc{wang2026bounds,
  title  = {Bounds on what tabulated isotherms certify for adsorptive separation screening},
  author = {Wang, Zijia and Hong, Haoliang and Li, Xuhui and Bai, Jingyang and Nie, Binjian},
  year   = {2026},
  note   = {Preprint},
  url    = {https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/}
}
```

## Attribution

Software and manuscript: Zijia Wang, Haoliang Hong, Xuhui Li, Jingyang Bai, and Binjian Nie (contacts above). Isotherm records shown in the explorer and summarised in `nce/` come from the NIST/ARPA-E adsorption database and published articles and retain their upstream terms; see [NOTICE.md](NOTICE.md). The project page is an original implementation informed by the organization of [VGGT](https://vgg-t.github.io/), [ReAct](https://react-lm.github.io/), [WebArena](https://webarena.dev/og/) and [Self-Refine](https://selfrefine.info/).

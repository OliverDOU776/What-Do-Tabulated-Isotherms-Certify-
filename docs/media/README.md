# Workbench recordings

These MP4s show actual interactions with the [public isotherm certifier](https://oliverdou776.github.io/What-Do-Tabulated-Isotherms-Certify-/explorer/). Each clip has an animated GIF, a poster, visible captions, click-target cursor overlays and an English WebVTT track. Screen captures are held and edited for readability; playback duration is not computation time.

| Recording | User workflow | Practical value and source |
|---|---|---|
| [Screen materials](screen-materials.mp4) | Ask whether CO₂/N₂ selectivity reaches 50 at 1 bar and 15% CO₂, run the check over 90 real pairs, filter the undetermined ones, inspect one material, loosen the Henry bound and export the CSV. | Certified yes, certified no and undetermined calls under the stated tolerance and Henry bound, and the materials a best-fit screen would have passed without certification. The browser performs lookups in envelope tables compiled by the Python package. |
| [Trust an extrapolation](trust-extrapolation.mp4) | Pick a real record whose upper 90% is hidden, compare six fits with the certified band, reveal the hidden measurements, and repeat on a record where the band misses some points. | See how far a single isotherm supports conclusions beyond its last point. Bands and fits were computed from the visible points only; records are a random sample of the paper's held-out test set (records measured up to at most 10 bar). |
| [Add measurements](plan-measurement.mp4) | Start from two zeolite 13X records cut at 1 bar and an undetermined check, read the suggested measurement, add the real CO₂ points and then the real N₂ points above 1 bar. | See how the certified interval responds to added points; the suggestion is a heuristic, not a certified resolution. The added points are the real ones from the source record; intervals after each extension were compiled by the Python package. |

Certified calls are relative to IAST, the isotherm class, the tolerance and the Henry bound. They are not predictions for real mixtures. `../explorer/data/reference.json` holds values from the Python engine that `tests/test_explorer.mjs` compares with the browser engine.


## Opening cartoon

`hero.mp4` and `hero.gif` show why screening zeolite 13X for CO₂/N₂ capture at S ≥ 300 cannot rely on fitted curves from 1 bar tables, and how certified bounds resolve the check once measurements reach 10 bar. The drawing is schematic and was authored as a CSS-animated SVG by Gemini 4 Carbon (High) from a written brief (`scripts/hero_story.html`), using exact numbers from the paper's Figure 1 example. To render the animations again, run `python scripts/render_hero.py`, which drives headless Chromium with frame-accurate seeking and encodes output through FFmpeg with libx264 (pass `--ffmpeg` or set `FFMPEG` if FFmpeg is not on the path).

## Repeat the workflow

From the repository root, serve the page with `python -m http.server 8000 --directory docs` and open `http://localhost:8000/explorer/`. Operate the controls listed above.

To rebuild the explorer data from ISODB records (about three CPU-hours; downloaded files are cached in the given directory):

```sh
python -m pip install -e '.[demo]'
python scripts/build_explorer_data.py --raw isodb_cache --only screen,extrapolate,measure,reference
```

To record and encode the clips again (FFmpeg with libx264 required):

```sh
python -m playwright install chromium
python scripts/record_demo.py --out captures
python scripts/render_demos.py --captures captures
```

`record_demo.py` drives the real page in a headless browser and stores, for each clip, the screenshots and a `take.json` with timestamps, captions and the positions of the operated elements. `render_demos.py` adds the caption band and the pointer overlay and writes H.264 MP4, an 840-pixel GIF, a PNG poster, WebVTT captions and a SHA-256 manifest.

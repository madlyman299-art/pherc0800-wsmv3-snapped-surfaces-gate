# WSM v3 surface snapping with a quantified geometric gate, applied to all six auto-grown PHerc. 0800 segments

Snapped tifxyz surfaces, full 9.94 cm² ink mapping, and a documented negative result across 7 readers.

## Summary

We applied the Winding Surface Model v3 (PhaseSnap) to all six published auto-grown segments of PHerc. 0800 (8.64 µm) and built a quantified geometric gate that verifies, node by node, that snapped surfaces sit on the correct sheet without winding jumps: 32,868 valid nodes, 93.32% weighted confirmation, 0.003% sheet switches, median displacement up to 1.83 voxels, max 7.00 voxels. We then rendered the full snapped area (58 tiles, 9.943 cm², ~91% of valid area) and read it with reader-v3, plus 19-piece pilots with 7 different ink readers, a 3-model ensemble, and a 15-depth sweep. Result: no ink signal anywhere (0/58 tiles, median reverse/direct ratio 1.0192), while the same chain reads known letters on PHerc. 0846B (ratio 0.4516). We release the snapped surfaces, the gate code and metrics, all maps and montages, so the community can reuse the surfaces and skip re-testing this exact configuration.

## Problem

Auto-grown segments drift off-sheet (PhaseSnap: 38.6% of ink labels in inter-sheet air on team meshes, 15.4% after snapping). Before blaming ink models, prove geometrically that surfaces are on-sheet, then test whether ink appears once geometry is fixed. PHerc. 0800 is hard: wrap bleed ~40% of rays with next-wrap peak within 7 voxels.

## Method

1. WSM v3 inference, 128³ tiles after T4 OOM at 192³ (deviation documented below), confirmation |phi-kstar| ≤ 0.55, anisotropy ≥ 0.30, |gradient| ≥ 0.03, displacement ≤ 7 voxels.
2. Geometric gate per segment: valid nodes, weighted confirmation %, sheet-switch %, displacement. Passed all 6 segments (93.32% weighted, 0.003% switches). See `gate.json` / `gate_metrics.csv` and `gate.py` in this repository.
3. Rendering 31-layer stacks, measured scale 8.68–8.75 µm/px.
4. Ink reading direct + true depth reversal kept[::-1] only, never far/scrambled: reader-v3, ink_9um, Argus V2, Hecate A/B, Studio soft-loss, v8-in, Reader V4 on 19 snapped pieces; full 58-tile reader-v3 mapping; geometric-mean ensemble of 3 readers (median 0.9860, 0/13 hot <0.5); 15-depth sweep d=-7..+7 flat (best delta -0.0087); reduced A-hn fine-tune on PHerc. 0268 (2 seeds × ~50 steps, TRACE absent from public files, 1.0013 → 0.9599, 0/20) — numbers only, no assets for that scroll are published here.
5. Positive control PHerc. 0846B: render control 0.9719, forward correlation 0.8677, reverse/forward letter-mask ratio 0.4516. The chain is not blind.

## Geometric gate results (all six segments)

| Segment | Valid nodes | Confirmation % | Sheet switches | Median displacement (vox) | Max displacement (vox) |
|---|---:|---:|---:|---:|---:|
| 20250108000000-auto_grown_20250108000001 | 5,520 | 92.07 | 0 | 1.73 | 7.00 |
| 20250108000002-auto_grown_20250108000003 | 6,336 | 92.69 | 0 | 1.83 | 7.00 |
| 20250108000004-auto_grown_20250108000005 | 5,664 | 94.03 | 0 | 1.78 | 7.00 |
| 20250108000006-auto_grown_20250108000007 | 4,704 | 94.06 | 0 | 1.49 | 6.69 |
| 20250108000008-auto_grown_20250108000009 | 5,976 | 92.72 | 1 | 1.63 | 7.00 |
| 20250108000010-auto_grown_20250108000011 | 4,668 | 94.95 | 0 | 1.37 | 7.00 |
| **Total / weighted** | **32,868** | **93.32** | **1 (0.003%)** | up to 1.83 | 7.00 |

## Ink-reading results

| Test | Coverage | Median reverse/direct | Hot tiles (<0.5) |
|---|---|---:|---:|
| 7 readers (reader-v3, ink_9um, Argus V2, Hecate A/B, Studio soft-loss, v8-in, Reader V4) | 19 pieces | 0.94–1.0489 across readers | 0 |
| Full reader-v3 mapping | 58 tiles, 9.943 cm² | 1.0192 | 0/58 |
| Geometric-mean ensemble of 3 readers | 13 | 0.9860 | 0/13 |
| 15-depth sweep d=-7..+7 | — | flat, best delta -0.0087 | — |
| Pilot PHerc. 0813 (same protocol, numbers only) | 18 | 1.0402 | 0/18 |
| Pilot PHerc. 0268 (same protocol, numbers only) | 20 | ~1.00 | 0/20 |
| Positive control PHerc. 0846B letter mask | — | 0.4516 | letters read |

No ink signal was found anywhere in this configuration. This is a documented negative result, not a claim that PHerc. 0800 contains no text.

## What the community gets

- Snapped tifxyz surfaces for the 6 segments with per-node gate metrics (companion dataset; see Assets below).
- Reusable gate code with thresholds and failure modes (`gate.py`).
- Complete negative map statistics (`gate.json`, `gate_metrics.csv`).
- Honest deviations log (below).

## Assets and availability

Large binary assets (snapped tifxyz surfaces for the 6 segments, side-by-side montages, and the full 58-tile mapping outputs) are distributed via the companion Hugging Face dataset linked from the Progress Prizes submission, under CC BY-NC 4.0. Source working files currently also live in the private Kaggle datasets `madlyman/herculex-0800-wsmv3-pilot` (snapped surfaces, gate.json, overlays, stats) and `madlyman/herculex-0800-wsmv3-cartographie-readerv3` (full mapping outputs); access on request if a file is not yet mirrored publicly. No model weights are published in this repository: no WSM v3 weights, no third-party reader weights, and no fine-tuned checkpoints.

## Deviations and limitations (honest log)

- WSM v3 inference used 128³ tiles after an out-of-memory failure at 192³ on a T4; this differs from larger-tile configurations and may affect snapping quality near tile borders.
- Confirmation thresholds (|phi-kstar| ≤ 0.55, anisotropy ≥ 0.30, |gradient| ≥ 0.03, displacement ≤ 7 voxels) are this project's choices; feedback on gate thresholds is especially welcome.
- Rendered scale measured 8.68–8.75 µm/px vs nominal 8.64 µm.
- Full mapping covers ~91% of valid snapped area (58 tiles, 9.943 cm²), not 100%.
- Reverse/direct ratio is the ink criterion used throughout; a ratio near 1.0 means no depth-asymmetric ink signal was detected by these readers, under these thresholds.
- Fine-tune and cross-scroll pilot numbers are reported for completeness; no assets for those scrolls are included.

## Licence

Code in this repository: MIT (see `LICENSE`). Companion dataset assets: CC BY-NC 4.0.

## Feedback

Feedback welcome, especially on the gate thresholds and on whether the snapped surfaces are useful for other readers or rendering settings.

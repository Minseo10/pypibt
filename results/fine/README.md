# Fine awareness sweep

## Setup

- Four 32×32 maps use open space, the original funnel, a 5×20 tall barrier, and two 7-cell-thick walls of length 18 around a 2-cell passage.
- Populations are 20, 50, and 100 robots. The configured aware fraction runs from 0 to 1 in 0.05 increments. Each condition uses 20 paired seeds.
- The distance-only baseline is shared at p=0. All 9,840 unique runs completed, and every robot reached its goal within 500 steps.
- The sweep took 18 minutes 31 seconds on the recorded machine, from the first to the last run. Analysis, replay, and packaging take additional time. Runtime depends on hardware.

## N=100 arrival results

Mean arrival steps across 20 seeds. Intervals below are 95% seed-bootstrap intervals for each method's paired difference from its distance-only baseline. The best displayed fractions were selected after inspecting this sweep and need independent confirmation.

| Map | Distance | Geometry at p=0.25 | Geometry at p=0.35 | Geometry at p=1 |
| --- | ---: | ---: | ---: | ---: |
| Tall barrier | 50.33 | 48.25 | 49.14 | 62.45 |
| Thick walls | 52.89 | 47.12 | 45.95 | 72.78 |

- Tall barrier at p=0.25 improves arrival by 2.08 steps relative to baseline, with paired interval [−2.94, −1.30]. At p=1 it is 12.12 steps slower.
- Thick walls at p=0.35 improves arrival by 6.94 steps, with paired interval [−8.48, −5.38]. At p=1 it is 19.89 steps slower.
- On thick walls, p=0.35 lowers mean waiting from 5.84 to 2.87 steps and the detour ratio from 1.468 to 1.344. Universal awareness raises the detour ratio to 2.024.
- The larger maps make the route choices consequential, but they also change free space and solo path length. These comparisons do not isolate obstacle shape from map difficulty.
- Open and funnel controls exactly reproduce 1,080 prior deterministic run summaries at the shared fractions. The new intermediate fractions reveal a broad midrange benefit on the dense funnel and thick walls, followed by deterioration near full awareness.

## Figures and evidence

- [Old and new obstacle layouts](figures/layout-comparison.png)
- [N=100 arrival curves with uncertainty](figures/n100-arrival.png)
- [Performance and prediction figures for every map](figures/)
- [Tall barrier replay](videos/barrier_tall-geometry-n100-p0.5-seed0.mp4) and [thumbnail](videos/barrier_tall-geometry-n100-p0.5-seed0.png)
- [Thick walls replay](videos/walls_thick-geometry-n100-p0.5-seed0.mp4) and [thumbnail](videos/walls_thick-geometry-n100-p0.5-seed0.png)
- [Per-run summaries](summary.csv), [aggregate metrics](aggregate.csv), [paired differences](paired_differences.csv), and [passive prediction diagnostics](prediction_summary.csv)
- [Run specification](specification.json), [raw runs](raw_runs.tar.gz), and [integrity manifest](manifest.json)

The replays illustrate recorded grid trajectories with Pymunk. They do not model robot dynamics. Extract the raw archive here to restore each run's configuration, robot metrics, prediction windows, provenance, and trajectory.

# Crowd Control experiment results

This report covers the latest study of how the fraction of congestion-aware robots, population size, and obstacle layout affect the whole group's arrival time. Moderate awareness improves arrival in several dense settings. Making every robot aware can instead cause long detours and delays.

## Experiment

- Four 32×32 layouts are tested: open space, a funnel, a tall 5×20 barrier, and two thick walls with a 2-cell passage. The [layout comparison](fine/figures/layout-comparison.png) shows the original and enlarged obstacles.
- Populations are 20, 50, and 100 robots. The configured aware fraction p runs from 0 to 1 in increments of 0.05, with 20 paired seeds per condition. The assigned aware count is floor(Np), so the realized fraction at N=50 can differ slightly from p.
- All robots share the same Priority Inheritance with Backtracking collision planner. Unaware robots prefer distance-based routes. Aware robots use either traffic or geometry costs. The p=0 run is the paired distance-only baseline for both methods.
- The 9,840 unique runs finished without a collision-validation failure. Every robot reached its goal within the 500-step horizon. The sweep took 18 minutes 31 seconds on the recorded machine, excluding later analysis and packaging.

![Original and enlarged obstacle layouts](fine/figures/layout-comparison.png)

| Route preference | Cost of moving from u to v |
| --- | --- |
| Distance | 1 |
| Traffic | 1 + weight × (F + beta × B) |
| Geometry | 1 + weight × (F + beta × B) / W(v) |

F counts other robots' predicted visits to v divided by the forecast horizon. B counts their predicted movement against u → v divided by that horizon. W(v) is a local obstacle-clearance proxy equal to clip(2 × obstacle distance − 1, 1, 5). The forecast horizon K is 10 steps, weight is 2, and beta is 2. These are route-preference costs rather than calibrated delay predictions. The [study guide](../docs/CROWD_STUDY.md) gives the exact definitions.

## Group arrival at N=100

Values are mean arrival steps across 20 paired seeds. All robots arrived, so capped arrival and ordinary arrival are equal. The last column is the geometry method's paired change from the distance baseline at the fixed comparison p=0.25. Negative values mean earlier arrival.

| Layout | Distance p=0 | Traffic p=0.25 | Geometry p=0.25 | Geometry p=1 | Geometry change at p=0.25, 95% interval |
| --- | ---: | ---: | ---: | ---: | --- |
| Open | 35.22 | 35.36 | 34.76 | 35.38 | −0.47 [−0.60, −0.33] |
| Funnel | 58.12 | 52.96 | 53.34 | 73.60 | −4.78 [−5.91, −3.59] |
| Tall barrier | 50.33 | 49.11 | 48.25 | 62.45 | −2.08 [−2.94, −1.30] |
| Thick walls | 52.89 | 47.18 | 47.12 | 72.78 | −5.77 [−7.20, −4.54] |

- The strongest fixed-fraction improvement is on thick walls at N=100: 5.77 fewer steps at p=0.25. At p=1 the geometry method takes 72.78 steps, 19.89 more than baseline.
- The full 0.05 sweep also observes 45.95 steps on thick walls at p=0.35, with a paired change of −6.94 [−8.48, −5.38]. This fraction was identified after inspecting the sweep. It is not an independently confirmed optimum.
- On thick walls, p=0.35 reduces mean waits from 5.84 to 2.87 and detour ratio from 1.468 to 1.344. At p=1 the detour ratio rises to 2.024.
- A larger obstacle also changes free space and solo path length. Differences from the historical small-obstacle results therefore do not isolate the effect of obstacle size alone.

The same p=0.25 comparison shows how the effect changes with population. Each entry is geometry mean arrival minus its paired distance baseline, in steps.

| Layout | N=20 | N=50 | N=100 |
| --- | ---: | ---: | ---: |
| Open | −0.12 | −0.26 | −0.47 |
| Funnel | −0.38 | −0.44 | −4.78 |
| Tall barrier | −0.71 | −0.41 | −2.08 |
| Thick walls | −0.77 | −1.90 | −5.77 |

![N=100 arrival curves for the two enlarged obstacles](fine/figures/n100-arrival.png)

The full performance plots cover all four layouts, three populations, and 21 awareness fractions. Solid curves use the geometry cost, dashed curves use the traffic cost, and blue, orange, and green indicate N=20, 50, and 100. Shaded bands are seed-bootstrap 95% intervals for each curve. Completion is 1.0 throughout, so the completion curves overlap.

**Open space**

![Open-space performance across awareness fractions](fine/figures/02-open-performance.png)

**Funnel**

![Funnel performance across awareness fractions](fine/figures/01-funnel-performance.png)

**Tall barrier**

![Tall-barrier performance across awareness fractions](fine/figures/00-barrier_tall-performance.png)

**Thick walls**

![Thick-walls performance across awareness fractions](fine/figures/03-walls_thick-performance.png)

The thick-walls burden plot separates aware and unaware robots' detours. The [other burden plots](fine/figures/) are available with the full artifact set.

![Aware and unaware detours on thick walls](fine/figures/03-walls_thick-burden.png)

## Does forecast risk predict waiting?

During distance-only runs, the two congestion scores are computed without changing robot movement. Each score is compared with the robot's actual waits in the following 10-step forecast window. Spearman measures whether higher scores tend to rank above lower scores when actual waiting rises. It ranges from −1 to 1 and is not a probability or a calibrated estimate of delay.

| Layout, N=100 | Traffic score Spearman | Geometry score Spearman |
| --- | ---: | ---: |
| Open | 0.310 | 0.298 |
| Funnel | 0.639 | 0.622 |
| Tall barrier | 0.496 | 0.493 |
| Thick walls | 0.541 | 0.535 |

Forecast risk has a stronger positive rank association with waiting in the funnel and thick walls than in open space. The geometry correction does not raise Spearman in these comparisons, even where geometry routing improves arrival. Passive correlation alone cannot explain the behavior after robots begin changing routes. The N=100 geometry-score diagnostics are shown below.

**Open space**

![Open-space forecast risk and observed waits](fine/figures/prediction-12-open-geometry.png)

**Funnel**

![Funnel forecast risk and observed waits](fine/figures/prediction-06-funnel-geometry.png)

**Tall barrier**

![Tall-barrier forecast risk and observed waits](fine/figures/prediction-00-barrier_tall-geometry.png)

**Thick walls**

![Thick-walls forecast risk and observed waits](fine/figures/prediction-18-walls_thick-geometry.png)

## Reading the metrics

- **Arrival steps:** Mean number of moves plus waits before reaching a goal. Lower is faster in simulation steps.
- **Capped arrival:** Mean first-arrival step with unfinished robots assigned the 500-step horizon. It equals arrival steps here because completion is 100%.
- **Wait gap:** Aware robots' mean waits minus unaware robots' mean waits. A negative value means aware robots wait less. It is undefined when either group is empty.
- **Detour ratio:** Actual moves divided by solo shortest-path distance. A value of 1.195 means 19.5% more movement than the solo shortest path.
- **Planning ms/step:** Mean computer processing time to calculate the whole swarm's next moves for one simulation step. It includes active forecasts, route costs, and PIBT, but excludes setup and passive diagnostics. It depends on hardware and is not physical robot speed.

## Figures, videos, and reproduction

- [Full report and artifact index](fine/)
- [All 9,840 run summaries](fine/summary.csv), [aggregate metrics](fine/aggregate.csv), [paired baseline differences](fine/paired_differences.csv), and [prediction statistics](fine/prediction_summary.csv)
- [Tall barrier replay](fine/videos/barrier_tall-geometry-n100-p0.5-seed0.mp4) and [thick walls replay](fine/videos/walls_thick-geometry-n100-p0.5-seed0.mp4), both for N=100, p=0.5, seed 0
- [Experiment specification](fine/specification.json), [compressed raw runs](fine/raw_runs.tar.gz), and [integrity manifest](fine/manifest.json)

The videos are Pymunk replays of recorded grid trajectories, not physical dynamics tests. The [study guide](../docs/CROWD_STUDY.md) includes commands to regenerate the sweep and figures. At the five shared fractions, 1,080 open and funnel run summaries reproduce the earlier deterministic outputs exactly.

## Scope and historical results

These findings concern synthetic grid maps with shared positions and goals. All tested runs complete, so the evidence distinguishes arrival, waiting, detours, and computation cost rather than failure rate. The data do not establish a universally best awareness fraction or performance on physical robots.

The earlier [main study](main/) used smaller point barriers and thin walls. Its [geometry controls](geometry/) and [parameter ablations](ablations/) also belong to those earlier layouts. They remain available for historical comparison but are not pooled with the enlarged-obstacle results.

# Advanced Engineering 365

Vishnu Karthick Pandian C · B.Tech Mechanical Engineering · Amrita Vishwa Vidyapeetham, Coimbatore

[Portfolio dashboard](index.html) · [Roadmap](ROADMAP.md) · [Progress](progress.json) · [Project history](project-history.json) · [Learning](learning-progress.json) · [Operating agreement](MISSION.md) · [Recovery](RUNBOOK.md)

Each milestone has its own public repository, standalone build, demo and verification workflow. This repository tracks the releases.

| Day | Project | Evidence | Release |
|---|---|---|---|
|001|[Structural-FEM-Engine](https://github.com/Vishnx18/Structural-FEM-Engine) · [Live solver](https://structural-fem-engine.vercel.app/)|[26 local tests](logs/001-tests.txt) · [Benchmarks](benchmark-results/001.json) · [Daily report](daily-reports/001.md)|[CI passed](https://github.com/Vishnx18/Structural-FEM-Engine/actions/runs/50442884305) · [Commit](https://github.com/Vishnx18/Structural-FEM-Engine/commit/e2acf253739eef574d2854c5a3bc610da82fca01)|
|002|[Truss-Cargo-Optimizer](https://github.com/Vishnx18/Truss-Cargo-Optimizer) · [Live cargo study](https://truss-cargo-optimizer.vercel.app/#cargo)|[32 local tests](logs/002-standalone.txt) · [360 LP checks](benchmark-results/002-reference.json) · [Daily report](daily-reports/002.md)|[CI passed](https://github.com/Vishnx18/Truss-Cargo-Optimizer/actions/runs/50632843532) · [Commit](https://github.com/Vishnx18/Truss-Cargo-Optimizer/commit/1522fa3ee865a0a8f8e7672b25c2a2a855d14d76)|
|003|[Truss-Gauge-Planner](https://github.com/Vishnx18/Truss-Gauge-Planner) · [Live planner](https://truss-gauge-planner.vercel.app/)|[16 local tests](logs/003-tests.txt) · [720 LP checks](benchmark-results/003-reference.json) · [Report](daily-reports/003.md)|[CI passed](https://github.com/Vishnx18/Truss-Gauge-Planner/actions/runs/50671354279) · [Commit](https://github.com/Vishnx18/Truss-Gauge-Planner/commit/75051b6b44f62339d214f27ea48dc40341829d73)|
|004|[Truss-Load-Designer](https://github.com/Vishnx18/Truss-Load-Designer) · [Live designer](https://truss-load-designer.vercel.app/)|[20 local tests](logs/004-tests.txt) · [93,600 LP blocks](benchmark-results/004-reference.json) · [Report](daily-reports/004.md)|[CI passed](https://github.com/Vishnx18/Truss-Load-Designer/actions/runs/50883928151) · [Commit](https://github.com/Vishnx18/Truss-Load-Designer/commit/172139757f2dfc92e5669034ccaec426b7e8e2fc)|
|005|[Damper-Band-Auditor](https://github.com/Vishnx18/Damper-Band-Auditor) · [Live auditor](https://damper-band-auditor.vercel.app/)|[18 local tests](logs/005-tests.txt) · [72 peak checks](benchmark-results/005-reference.json) · [Report](daily-reports/005.md)|[CI passed](https://github.com/Vishnx18/Damper-Band-Auditor/actions/runs/51151427567) · [Commit](https://github.com/Vishnx18/Damper-Band-Auditor/commit/7a75eee5e97e5c2897822c996fd397131412d6f9)|
|006|[Damper-Phase-Atlas](https://github.com/Vishnx18/Damper-Phase-Atlas) · [Live simulation](https://damper-phase-atlas.vercel.app/)|[20 tests](logs/006-tests.txt) · [180 phase checks](benchmark-results/006-reference.json) · [Report](daily-reports/006.md)|[CI passed](https://github.com/Vishnx18/Damper-Phase-Atlas/actions/runs/51422319154) · [Commit](https://github.com/Vishnx18/Damper-Phase-Atlas/commit/548a007fe96eb3b09c4fb690d0b0a8d36a67568a)|
|007|[Damper-Stop-Selector](https://github.com/Vishnx18/Damper-Stop-Selector) · [Live study](https://damper-stop-selector.vercel.app/)|[19 tests](logs/007-tests.txt) · [72 trajectories](benchmark-results/007-reference.json) · [Report](daily-reports/007.md)|[CI](https://github.com/Vishnx18/Damper-Stop-Selector/actions/runs/51654985178) · [Commit](https://github.com/Vishnx18/Damper-Stop-Selector/commit/ef18b7613a0558ef29523962189bd6019d0b4c53)|

**Day 001** · [Video](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/assets/Truss-Demo.mp4) · [PDF](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/docs/Truss-Report.pdf) · [Practice](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/LEARN.md) · [Interview](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/INTERVIEW.md)

Start with index.html after extracting the complete archive. Local project links expect adjacent source directories. The dashboard includes both extracted files and verified GitHub references. A local milestone describes a verified component. The published count requires a remote commit and passing CI. Flagships require integration evidence. All implementation so far is AI-generated. No personal learning activity has been marked complete.

## Current evidence

| Domain | Technologies | Verification | Learning |
|---|---|---|---|
| Computational mechanics | JavaScript · Node · Python · NumPy · SciPy | 26 solver tests on Day 001, 32 tests and 360 LP checks on Day 002, 16 tests and 720 LP checks on Day 003, 20 tests and 93,600 LP blocks on Day 004, 18 tests and 72 peak checks on Day 005, 20 tests and 180 phase checks on Day 006, 19 tests and 72 trajectories on Day 007, Chromium on all seven | 0 personal tasks confirmed |

The 480-DOF case took 8.75 ms for sparse elimination and 35.83 ms for the dense baseline, both medians over 15 runs. Dense was faster for 60 DOF. [Compare all measurements](benchmark-results/001.json) and [inspect the architecture](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/ARCHITECTURE.md).

![Five-bay truss with axial stress colours](https://raw.githubusercontent.com/Vishnx18/Structural-FEM-Engine/main/assets/cantilever.png)

[Flagship register](flagship-projects/README.md) · [Monthly reviews](monthly-reports/README.md) · [Research references](research-references/001.md)

## 002 · Conserved cargo study

[Open the 3D cargo study](https://truss-cargo-optimizer.vercel.app/#cargo). Try to reach 32.5 MPa by moving cargo without changing the total. [Release evidence](daily-reports/002.md) includes an independent LP comparison. The 3.18× median improvement applies to a nine-vector solution batch. The application uses local JSON export. [Supabase](supabase/README.md) holds the verified records, benchmarks and synthetic runs for all seven releases. Personal cloud saves are disabled.

![Cargo study from Chromium](assets/Cargo-Study.png)

## 003 · Which gauge can go offline?

[Try the five-gauge study](https://truss-gauge-planner.vercel.app/) at ±0.60 µε and switch placement methods. The robust layout distinguishes all modeled fault locations after any single known outage at this bound. A layout optimized for intact readings admits an ambiguity. At six gauges the advantage disappears. [Proof and limits](https://github.com/Vishnx18/Truss-Gauge-Planner/blob/main/THEORY.md) · [Source](https://github.com/Vishnx18/Truss-Gauge-Planner/commit/48e4a24d05cc293325cefd7f60cafa4a881a80e2) · [Interview](interview-preparation/003.md)

![Synthetic layout search rendered in Chromium](https://github.com/Vishnx18/Truss-Gauge-Planner/raw/main/assets/study.png)

## 004 · Where should the test load go?

[Open the load designer](https://truss-load-designer.vercel.app/). Start at 30 kN and ±5% calibration error. Compare both planning methods at 25 MPa and then 15 MPa. The advantage of planning for uncertainty disappears at the tighter cap. [Implementation](https://github.com/Vishnx18/Truss-Load-Designer/commit/bf89bdabdd1f766407143299c8a1fdffdc9dc880) · [Report](https://github.com/Vishnx18/Truss-Load-Designer/blob/172139757f2dfc92e5669034ccaec426b7e8e2fc/docs/Report.md) · [Practice](interview-preparation/004.md)

![Load positions and the first ambiguous measurement](https://github.com/Vishnx18/Truss-Load-Designer/raw/172139757f2dfc92e5669034ccaec426b7e8e2fc/assets/study.png)

## 005 · Which speeds exceed the motion limits?

[Compare the damper designs](https://damper-band-auditor.vercel.app/) at 540 RPM. The two endpoint checks miss the primary displacement exceedance on cartridge #20. The continuous stiffness calculation selects #14. [Source](https://github.com/Vishnx18/Damper-Band-Auditor/commit/1511b0c20ee6e918baac08260a416fad8b49afa5) · [Report](https://github.com/Vishnx18/Damper-Band-Auditor/blob/7a75eee5e97e5c2897822c996fd397131412d6f9/docs/Report.md) · [Practice](interview-preparation/005.md)

![Vibration envelope and motion limits](https://github.com/Vishnx18/Damper-Band-Auditor/raw/7a75eee5e97e5c2897822c996fd397131412d6f9/assets/study.png)

## 006 · When does a startup touch the stop?

[Replay the ramp](https://damper-phase-atlas.vercel.app/) at 0° and 101°. The second run reaches a stop between two displacement samples. [Source](https://github.com/Vishnx18/Damper-Phase-Atlas/commit/bdde0e065fd24aa88189a9a6c7c56434aed8fdc4) · [Report](https://github.com/Vishnx18/Damper-Phase-Atlas/blob/548a007fe96eb3b09c4fb690d0b0a8d36a67568a/docs/Report.md) · [Practice](interview-preparation/006.md)

![Startup phase atlas and relative stroke](https://github.com/Vishnx18/Damper-Phase-Atlas/raw/548a007fe96eb3b09c4fb690d0b0a8d36a67568a/assets/study.png)

## 007 · Does the worst starting phase change after contact?

[Inspect the 20 kN/m liner](https://damper-stop-selector.vercel.app/) and compare 15° against 135°. One passes the 1.8 mm limit and the other exceeds it. The sampled study chooses 40 kN/m. [Source](https://github.com/Vishnx18/Damper-Stop-Selector/commit/8456854f94ec14999b17668011509ad6f4617ebd) · [Report](https://github.com/Vishnx18/Damper-Stop-Selector/blob/ef18b7613a0558ef29523962189bd6019d0b4c53/docs/Report.md) · [Practice](interview-preparation/007.md)

![Paired stop-force histories](https://github.com/Vishnx18/Damper-Stop-Selector/raw/ef18b7613a0558ef29523962189bd6019d0b4c53/assets/study.png)

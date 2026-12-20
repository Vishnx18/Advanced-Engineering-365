# Advanced Engineering 365

Vishnu Karthick Pandian C · B.Tech Mechanical Engineering · Amrita Vishwa Vidyapeetham, Coimbatore

[Portfolio dashboard](index.html) · [Roadmap](ROADMAP.md) · [Progress](progress.json) · [Project history](project-history.json) · [Learning](learning-progress.json) · [Operating agreement](MISSION.md) · [Recovery](RUNBOOK.md)

Each milestone has its own public repository, standalone build, demo and verification workflow. This repository tracks the releases.

| Day | Project | Evidence | Release |
|---|---|---|---|
|001|[Structural-FEM-Engine](https://github.com/Vishnx18/Structural-FEM-Engine) · [Live solver](https://structural-fem-engine.vercel.app/)|[26 local tests](logs/001-tests.txt) · [Benchmarks](benchmark-results/001.json) · [Daily report](daily-reports/001.md)|[CI passed](https://github.com/Vishnx18/Structural-FEM-Engine/actions/runs/50442884305) · [Commit](https://github.com/Vishnx18/Structural-FEM-Engine/commit/e2acf253739eef574d2854c5a3bc610da82fca01)|
|002|[Truss-Cargo-Optimizer](https://github.com/Vishnx18/Truss-Cargo-Optimizer) · [Live cargo study](https://truss-cargo-optimizer.vercel.app/#cargo)|[32 local tests](logs/002-standalone.txt) · [360 LP checks](benchmark-results/002-reference.json) · [Daily report](daily-reports/002.md)|[CI passed](https://github.com/Vishnx18/Truss-Cargo-Optimizer/actions/runs/50632843532) · [Commit](https://github.com/Vishnx18/Truss-Cargo-Optimizer/commit/1522fa3ee865a0a8f8e7672b25c2a2a855d14d76)|

**Day 001** · [Video](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/assets/Truss-Demo.mp4) · [PDF](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/docs/Truss-Report.pdf) · [Practice](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/LEARN.md) · [Interview](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/INTERVIEW.md)

Start with index.html after extracting the complete archive. Local project links expect adjacent source directories. The dashboard includes both extracted files and verified GitHub references. A local milestone describes a verified component. The published count requires a remote commit and passing CI. Flagships require integration evidence. All implementation so far is AI-generated. No personal learning activity has been marked complete.

## Current evidence

| Domain | Technologies | Verification | Learning |
|---|---|---|---|
| Computational mechanics | JavaScript · Node · Python · NumPy · SciPy | 26 solver tests on Day 001, 32 tests and 360 LP checks on Day 002, Chromium on both | 0 personal tasks confirmed |

The 480-DOF case took 8.75 ms for sparse elimination and 35.83 ms for the dense baseline, both medians over 15 runs. Dense was faster for 60 DOF. [Compare all measurements](benchmark-results/001.json) and [inspect the architecture](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/ARCHITECTURE.md).

![Five-bay truss with axial stress colours](https://raw.githubusercontent.com/Vishnx18/Structural-FEM-Engine/main/assets/cantilever.png)

[Flagship register](flagship-projects/README.md) · [Monthly reviews](monthly-reports/README.md) · [Research references](research-references/001.md)

## 002 · Conserved cargo study

[Open the 3D cargo study](https://truss-cargo-optimizer.vercel.app/#cargo). Try to reach 32.5 MPa by moving cargo without changing the total. [Release evidence](daily-reports/002.md) includes an independent LP comparison. The 3.18× median improvement applies to a nine-vector solution batch. The application uses local JSON export. [Supabase](supabase/README.md) holds the verified records, benchmarks and synthetic runs for both releases. Personal cloud saves are disabled.

![Cargo study from Chromium](assets/Cargo-Study.png)

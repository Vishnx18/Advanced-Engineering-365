# Advanced Engineering 365

Vishnu Karthick Pandian C · B.Tech Mechanical Engineering · Amrita Vishwa Vidyapeetham, Coimbatore

[Portfolio dashboard](index.html) · [Roadmap](ROADMAP.md) · [Progress](progress.json) · [Project history](project-history.json) · [Learning](learning-progress.json) · [Operating agreement](MISSION.md) · [Recovery](RUNBOOK.md)

| Day | Component | Evidence | Release |
|---|---|---|---|
|001|[Structural-FEM-Engine](https://github.com/Vishnx18/Structural-FEM-Engine) · 3D axial statics|[26 local tests](logs/001-tests.txt) · [Benchmarks](benchmark-results/001.json) · [Daily report](daily-reports/001.md)|[CI passed](https://github.com/Vishnx18/Structural-FEM-Engine/actions/runs/50442884305) · [Commit](https://github.com/Vishnx18/Structural-FEM-Engine/commit/e2acf253739eef574d2854c5a3bc610da82fca01)|
|002|[Conserved cargo study](https://structural-fem-engine.vercel.app/) · 3D truss extension|[32 local tests](logs/002-tests.txt) · [360 LP checks](benchmark-results/002-reference.json) · [Daily report](daily-reports/002.md)|[Source](https://github.com/Vishnx18/Structural-FEM-Engine/commit/2570f82dc0d28b3872aea0976a04d462aaa421b7) · [Signed-out CI passed](https://github.com/Vishnx18/Structural-FEM-Engine/actions/runs/50531192426)|

**Day 001** · [Video](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/assets/Truss-Demo.mp4) · [PDF](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/docs/Truss-Report.pdf) · [Practice](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/LEARN.md) · [Interview](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/INTERVIEW.md)

Start with index.html after extracting the complete archive. Local project links expect adjacent source directories. The dashboard includes both extracted files and verified GitHub references. A local milestone describes a verified component. The published count requires a remote commit and passing CI. Flagships require integration evidence. All implementation so far is AI-generated. No personal learning activity has been marked complete.

## Current evidence

| Domain | Technologies | Verification | Learning |
|---|---|---|---|
| Computational mechanics | JavaScript · Node · Python · NumPy · SciPy | 26 test cases, three reference models and an offline Chromium run | 0 personal tasks confirmed |

The 480-DOF case took 8.75 ms for sparse elimination and 35.83 ms for the dense baseline, both medians over 15 runs. Dense was faster for 60 DOF. [Compare all measurements](benchmark-results/001.json) and [inspect the architecture](https://github.com/Vishnx18/Structural-FEM-Engine/blob/main/ARCHITECTURE.md).

![Five-bay truss with axial stress colours](https://raw.githubusercontent.com/Vishnx18/Structural-FEM-Engine/main/assets/cantilever.png)

[Flagship register](flagship-projects/README.md) · [Monthly reviews](monthly-reports/README.md) · [Research references](research-references/001.md)

## 002 · Conserved cargo study

[Open the 3D application](https://structural-fem-engine.vercel.app/) and select **Cargo study**. Try to reach 32.5 MPa by moving cargo without changing the total. [Release evidence](daily-reports/002.md) includes an independent LP comparison. The 3.18× median improvement applies to a nine-vector solution batch. The application uses local JSON export. Supabase is pending connection.

![Cargo study from Chromium](assets/Cargo-Study.png)

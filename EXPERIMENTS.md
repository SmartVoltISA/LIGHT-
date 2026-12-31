# EXPERIMENTS — Проверка LIGHT

## E0 — классический предел

Проверить, какие явления полностью описываются классической электродинамикой, а какие требуют квантового описания.

Критерий: заранее определить наблюдаемую величину и модельный предел.

## E1 — двойная щель

Проверить интерференцию при уменьшении интенсивности до режима регистрации отдельных фотонов.

Наблюдение: накопленная статистика сохраняет интерференционную структуру при подходящих условиях.

## E2 — фотоэффект

Связать частоту света с энергией электронов и проверить квантовое соотношение.

## E3 — поляризация

Проверить передачу и преобразование поляризационного состояния.

## E4 — спектральная передача

Измерить, как частота/спектр кодируют различимые состояния при прохождении через систему.

## E5 — light-by-light scattering

Высокоэнергетический тест QED: фотоны могут взаимодействовать косвенно через квантовые процессы. ATLAS сообщил прямое свидетельство такого рассеяния.

## Метод Ω-Stand

Для каждого нового эксперимента фиксировать:

`HYP-ID → гипотеза → H0 → метрика → параметры → тест → критерий → результат → воспроизводимость`.

Нельзя менять критерий успеха после получения результата.


## Ω-BOUNDARY-001 — свет, тень и динамика границы

- Report: `docs/OMEGA-BOUNDARY-001-SHADOW-AND-BOUNDARY-DYNAMICS-2026-12-31.md`.
- Executable analytical model: `experiments/omega_boundary_001.py` (Python standard library only).
- Checks: geometric projection rate versus c; equality boundary of independently prescribed fields; stationary control.
- Evidence class: analytical/computational model check, not physical experiment. See report for assumptions, controls and limitations.


## Ω-MULTIBOUNDARY-002 — множественные границы и топология уровней

- Report: `docs/OMEGA-MULTIBOUNDARY-002-LEVEL-SET-TOPOLOGY-2026-12-31.md`.
- Model: `experiments/omega_multiboundary_002.py`.
- Results: `experiments/results/omega_multiboundary_002_results.json`.
- Checks: multiple level-set crossings, topology change, static control and grid convergence. Synthetic model only; not a physical optical experiment.


## Ω-MULTIBOUNDARY-003 — устойчивость границ к шуму

- Report: `docs/OMEGA-MULTIBOUNDARY-003-NOISE-ROBUSTNESS-2026-12-31.md`.
- Model: `experiments/omega_multiboundary_003.py`.
- Results: `experiments/results/omega_multiboundary_003_results.json`.
- 20 seeds × 6 noise amplitudes; raw versus 9-point moving-average threshold crossings. Synthetic model only.


## Ω-MULTIBOUNDARY-004 — двумерная топология областей уровня

- Report: `docs/OMEGA-MULTIBOUNDARY-004-2D-LEVEL-SET-TOPOLOGY-2026-12-31.md`.
- Model: `experiments/omega_multiboundary_004.py`.
- Results: `experiments/results/omega_multiboundary_004_results.json`.
- Checks: component split, threshold dependence and grid-size consistency. Synthetic scalar-field model only.


## Ω-BOUNDARY-IDENTITY-005 — свойства границ и отклик материала

- Report: `docs/OMEGA-BOUNDARY-IDENTITY-005-MATERIAL-RESPONSE-2026-12-31.md`.
- Model: `experiments/omega_boundary_identity_005.py`.
- Results: `experiments/results/omega_boundary_identity_005_results.json`.
- Compared three illustrative field-to-response mappings, 1–4 source configurations, threshold sensitivity and 20 deterministic noise seeds.
- For two sources, the linear response produced crossing counts [2,2,4,4,4], while saturating and cooperative responses produced [2,2,2,4,4]. Four crossings are therefore model-dependent, not universal.
- Synthetic computational model only; no calibrated material law or physical experiment.


## Ω-BOUNDARY-PHASE-006 — материальный отклик и фазовые границы

- Report: `docs/OMEGA-BOUNDARY-PHASE-006-MATERIAL-INTERFACES-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_006.py`.
- Results: `experiments/results/omega_boundary_phase_006_results.json`.
- Abstract Allen–Cahn phase-field model; four zero-level interfaces appear for the baseline parameters. Synthetic computation only, not a physical experiment.


## Ω-BOUNDARY-PHASE-007 — численная сходимость и устойчивость четырёх интерфейсов

- Report: `docs/OMEGA-BOUNDARY-PHASE-007-NUMERICAL-CONVERGENCE-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_007.py`.
- Results: `experiments/results/omega_boundary_phase_007_results.json`.
- Stable grid refinements at 201, 401 and 801 points retained four zero crossings; maximum root error relative to the 801-point reference fell from 0.0021632 to 0.0004100.
- At 401 points, reducing dt from 0.002 to 0.001 changed roots by at most 3.66e-5.
- An 801-point run with dt=0.004 was unstable; smaller dt restored finite results. This is numerical instability, not physical evidence.
- Synthetic phase-field numerical audit only; no real material or calibrated physical parameters.


## Ω-BOUNDARY-PHASE-008 — сравнение типов интерфейсов

- Report: `docs/OMEGA-BOUNDARY-PHASE-008-CROSS-DOMAIN-INTERFACE-COMPARISON-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_008.py`; results: `experiments/results/omega_boundary_phase_008_results.json`.
- Compared phase-order, density-like, scalar magnetization-like and concentration-like profiles on a 12,001-point 1D grid.
- Two separated domains produced four threshold crossings in all four baseline profiles; one-domain controls produced two. Threshold and noise sensitivity were explicitly tested.
- Synthetic phenomenological comparison only. Density/concentration PDEs and micromagnetics were not dynamically solved; no universal four-boundary law is claimed.


## Ω-BOUNDARY-PHASE-009 — динамические PDE-интерфейсы

- Report: `docs/OMEGA-BOUNDARY-PHASE-009-DYNAMIC-PDE-INTERFACES-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_009.py`; results: `experiments/results/omega_boundary_phase_009_results.json`.
- Implemented Allen–Cahn-type phase relaxation, conservative Cahn–Hilliard scalar, scalar Landau magnetization proxy, and diffusion-relaxation concentration model.
- Four interfaces persisted over the sampled time windows; one-domain controls yielded two in each model.
- Cahn–Hilliard conserved the mean under periodic boundaries; diffusion-relaxation did not. Synthetic PDE comparison only; scalar magnetic proxy is not LLG micromagnetics.


## Ω-BOUNDARY-PHASE-010 — топологические переходы интерфейсов

- Report: `docs/OMEGA-BOUNDARY-PHASE-010-TOPOLOGY-TRANSITIONS-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_010.py`; results: `experiments/results/omega_boundary_phase_010_results.json`.
- Scanned separation, one-domain amplitude and threshold for a two-Gaussian superlevel set.
- At q=0.35 and width=1, the symmetric model changes from 2 to 4 crossings at critical separation d≈2.640431.
- A single-domain control gives 2 crossings. This is an analytic topology test, not a dynamic PDE or physical-material experiment.


## Ω-BOUNDARY-PHASE-011 — спонтанное образование доменов и коарсениг

- Report: `docs/OMEGA-BOUNDARY-PHASE-011-SPONTANEOUS-DOMAINS-COARSENING-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_011.py`; results: `experiments/results/omega_boundary_phase_011_results.json`.
- 1-D periodic Allen–Cahn gradient flow started from small correlated random perturbations of a homogeneous state; no domains were prescribed.
- Across 20 seeds, median zero-crossing count fell from 27 initially to 2 by t=5; final distribution: 0 crossings (3), 2 (11), 4 (6).
- Exact homogeneous and stable r=0 controls included. Result supports spontaneous domain formation and coarsening in this model, not a universal four-boundary law.


## Ω-BOUNDARY-PHASE-012 — двумерное спонтанное образование доменов

- Report: `docs/OMEGA-BOUNDARY-PHASE-012-2D-SPONTANEOUS-DOMAINS-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_012.py`; results: `experiments/results/omega_boundary_phase_012_results.json`.
- 2D periodic scalar Allen–Cahn model, 96×96 grid, 10 independent seeds, random near-zero initial condition.
- Median periodic sign-changing edge count declined from 9,225 at t=0 to 390 at t=80; median discrete free-energy density declined to -0.2204.
- Stable homogeneous control (R=-1) decayed to RMS order parameter 3.61e-40.
- Synthetic model only. Component labels do not merge across periodic seams; edge count is the primary interface metric.


## Ω-BOUNDARY-PHASE-013 — сравнение 2D Allen–Cahn и Cahn–Hilliard

- Report: `docs/OMEGA-BOUNDARY-PHASE-013-2D-ALLEN-CAHN-VS-CAHN-HILLIARD-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_013.py`; results: `experiments/results/omega_boundary_phase_013_results.json`.
- Matched 64×64 periodic grid, same zero-mean initial fields for five seeds, Fourier semi-implicit integration to t=10.
- Median sign-changing grid-edge count: both 4064 initially; at t=10 Allen–Cahn 450, Cahn–Hilliard 1316.
- Cahn–Hilliard mean drift ≤5.1e-17; Allen–Cahn is non-conservative. Sampled model energy decreased in all ten trajectories.
- Dimensionless exploratory comparison only; different PDE time scales, no material calibration, and edge count is a grid-dependent interface proxy.


## Ω-BOUNDARY-PHASE-014 — пространственная и временная сходимость

- Report: `docs/OMEGA-BOUNDARY-PHASE-014-SPATIAL-TEMPORAL-CONVERGENCE-2026-12-31.md`.
- Model: `experiments/omega_boundary_phase_014.py`; results: `experiments/results/omega_boundary_phase_014_results.json`.
- Compared 64², 128² and 256² periodic grids, two seeds per grid, at fixed physical domain and smoothed-noise correlation length.
- At t=1, Manhattan length proxy for Allen–Cahn: 267.50, 255.75, 280.50; for Cahn–Hilliard: 310.50, 315.00, 347.63. Spatial convergence is not established.
- Halving dt at N=64, seed 0 preserved edge counts for both models; this is a limited time-step check.
- Two-seed exploratory audit; edge×dx is orientation-biased, not a sub-grid contour estimator. No material calibration.


## Ω-BOUNDARY-PHASE-015 — валидация периодической marching-squares метрики

- Report: `docs/OMEGA-BOUNDARY-PHASE-015-MARCHING-SQUARES-METRIC-VALIDATION-2027-01-01.md`.
- Model: `experiments/omega_boundary_phase_015.py`; results: `experiments/results/omega_boundary_phase_015_results.json`.
- Validated periodic contour length on analytic circles and rotated ellipses at 64², 128², 256² and 512².
- Circle perimeter relative error decreased from 0.06119% to 0.00095%; ellipse maximum angle-sweep error decreased from 0.25671% to 0.00381%.
- A circle crossing the periodic seam retained the same convergence trend.
- Geometry-metric validation only; no phase-field PDE or physical material was simulated. Saddle-cell ambiguity and noisy/percolating contours remain open checks.


## Ω-BOUNDARY-PHASE-016 — повторное измерение фазовых границ

- Report: `docs/OMEGA-BOUNDARY-PHASE-016-REMEASUREMENT-2027-01-01.md`.
- Model: `experiments/omega_boundary_phase_016.py`; results: `experiments/results/omega_boundary_phase_016_results.json`.
- Re-ran the exact saved Ω-013 specification (N=64, BOX=64, five seeds, t=10) and measured periodic marching-squares length at thresholds −0.02, 0, +0.02.
- At t=10 and threshold 0, median contour length: 350.89 (Allen–Cahn), 1040.19 (Cahn–Hilliard); edge×dx proxies: 450 and 1316 respectively.
- Manhattan edge proxy is larger than marching-squares local segment length in this setup; threshold sensitivity differs between models.
- Audit found Ω-014 uses a different box length, grid set, seed count and final time from the saved Ω-013 script; these are not one matched convergence series.
- Five seeds, one grid, dimensionless PDEs; exploratory remeasurement, not material physics. Saddle topology and loop reconstruction remain open.


### Ω-016 — provenance correction (2027-01-01)
- The initially committed Ω-016 JSON was manually assembled, not captured from an execution. It has been replaced by a compact result file based on completed execution of all 10 trajectories (2 models × 5 seeds × 5000 steps).
- The execution used scipy.fft as a compatible FFT backend; model equations, parameters, seeds, time step, grid and measurement rules were retained.
- Treat the revised JSON and appended report note as the authoritative run record. This remains an exploratory dimensionless numerical remeasurement, not physical validation.


## Ω-BOUNDARY-PHASE-009–012 — статический аудит (2027-01-01)

- Добавлен код-аудит уравнений, инициализаций, контролей, периодических условий и численной устойчивости.
- Ω-010 критическое расстояние независимо подтверждено аналитически: 2.640431256487184.
- Ω-009, Ω-011 и Ω-012 не были полностью повторно запущены; их JSON-числа остаются архивными и не rerun-верифицированными.
- Ограничения по числу доменов, периодическим компонентам и зависимости результата от начального профиля явно зафиксированы.
- Подробности: docs/OMEGA-BOUNDARY-PHASE-009-012-STATIC-AUDIT-2027-01-01.md.


## Ω-BOUNDARY-TRANSFER-017 — выполненный междоменный тест

- Code: `experiments/omega_boundary_transfer_017.py`; results: `experiments/results/omega_boundary_transfer_017_results.json`; report: `docs/OMEGA-BOUNDARY-TRANSFER-017-RESULTS-2027-01-01.md`.
- Three synthetic graph substrates, 256 nodes each, ten seeds per domain; one shared threshold-based graph-boundary extractor.
- Clean median F1 = 1.000 in all domains; shuffled-label separation and homogeneous controls passed.
- Stress-noise median F1: 0.344 (lattice), 0.585 (information SBM), 0.752 (synthetic AI graph). All fail the preregistered ≥0.80 noise criterion.
- Overall preregistered transfer claim: NOT PASSED. The result supports clean-data measurement portability only, not robust noisy transfer or common physical/dynamical law.
- Rewiring F1 is diagnostic only because ground truth is recomputed from the same labels on the rewired graph.


## Ω-BOUNDARY-TRANSFER-018 — held-out noise-response pilot

- Code: `experiments/omega_boundary_transfer_018.py`; results: `experiments/results/omega_boundary_transfer_018_results.json`; report: `docs/OMEGA-BOUNDARY-TRANSFER-018-RESULTS-2027-01-01.md`.
- Three synthetic graph substrates; 256 nodes each; 30 calibration seeds and 50 held-out test seeds per domain.
- Noise amplitude swept from 0.00 to 0.80 in 0.05 increments. Fixed threshold q=0 compared with supervised threshold calibration selected on training seeds.
- First sampled noise amplitude where held-out median boundary F1 falls below 0.80: 0.55 (physical lattice), 0.60 (information SBM), 0.65 (synthetic AI graph).
- Threshold calibration did not consistently improve held-out results. Node balanced accuracy remained higher than boundary F1 near the degradation region.
- Exploratory pilot, not preregistered or confirmatory. Synthetic encoded-label benchmark only; no physical or deployed-AI inference.


## Ω-BOUNDARY-TRANSFER-019 — matched-rate error topology

- Code: `experiments/omega_boundary_transfer_019.py`; results: `experiments/results/omega_boundary_transfer_019_results.json`; report: `docs/OMEGA-BOUNDARY-TRANSFER-019-RESULTS-2027-01-01.md`.
- Three synthetic graph substrates, 256 nodes each, 50 seeds per domain; node error rates 1–20%.
- Compared random node-label flips with graph-connected clustered flips at exactly matched error counts.
- At 10% errors, median boundary F1 random vs clustered: lattice 0.361/0.619, information SBM 0.640/0.676, synthetic AI graph 0.787/0.801. Node accuracy is identical between paired conditions.
- Clustered errors retained higher median boundary F1 at every tested rate. Effect is much larger on the lattice than on the denser graph substrates.
- Connectivity audit: 3,000 generated clustered error sets were connected. Synthetic controlled test only; no real-world or universal-law inference.

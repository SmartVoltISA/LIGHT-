# LIGHT — СВЕТ — 光

Исследовательский репозиторий о природе света: от классической электродинамики до квантового поля, взаимодействия, информации и структурного анализа.

## Цель
Построить проверяемую карту света без подмены физики философской интерпретацией.

## Метод
1. **Факт** — установленная физика и эксперимент.
2. **Модель** — математическое описание фактов.
3. **Гипотеза** — наше предположение, требующее проверки.
4. **Тест** — наблюдение или вычисление, способное различить гипотезы.

## Базовая рабочая цепочка

`поле → возбуждение → распространение → взаимодействие → изменение состояния → измерение`

Это рабочая схема, а не утверждение о фундаментальной онтологии.

## Ветки

- `FIELD.md` — электромагнитное поле
- `PHOTON.md` — фотон и его состояния
- `PROPAGATION.md` — распространение, c и причинность
- `INTERACTION.md` — взаимодействие света и материи
- `INFORMATION.md` — различимые состояния и информация
- `GEOMETRY.md` — пространство-время и световой конус
- `Ω_MAPPING.md` — сопоставление с архитектурой Ω
- `EXPERIMENTS.md` — проверяемые тесты
- `QUESTIONS.md` — открытые вопросы
- `CHANGELOG.md` — история фиксаций

## Правило

Ни одна архитектурная интерпретация не считается физическим фактом без отдельного обоснования и проверяемого следствия.


## Полная исследовательская программа

- `docs/OMEGA-SPECTRUM-PROGRAM-2026-12-19.md` — программа исследования полного электромагнитного спектра, взаимодействий света и материи, энергетических контролей и структурных ответов.
- `archive/README.md` — индекс перенесённых экспериментов OMEGA-LIGHT-001–008 и аудита воспроизводимости.
- `archive/omega-structure-engine/` — исходные скрипты, тесты, результаты JSON и протоколы экспериментов 001–008, перенесённые из OMEGA-STRUCTURE-ENGINE.

**Статус:** архив перенесён; программа полного спектра сформирована. Полный спектральный обзор ещё не проведён. Эксперимент 008 не является сканированием электромагнитного спектра.

- `data/spectrum_registry_v1.json` — machine-readable initial coverage registry across the electromagnetic spectrum; all bands currently marked not_started.
- `docs/OMEGA-SPECTRUM-COVERAGE-REGISTRY-v1.0-2026-12-19.md` — registry definitions, coverage caveats and next implementation gate.

- `src/omega_spectrum/` — dependency-free registry validation and finite logarithmic frequency-grid generation.
- `tests/test_frequency_grid.py`, `tests/test_schema.py` — implementation tests (execution status must be checked in the reproduction log).
- `docs/OMEGA-SPECTRUM-IMPLEMENTATION-001.md` — implementation scope and scan boundaries.
- `docs/OMEGA-LIGHT-REPRODUCTION-CAMPAIGN-BASELINE-2026-12-19.md` — source-archive SHA audit and exact rerun acceptance criteria.

- `docs/OMEGA-MULTIBOUNDARY-002-LEVEL-SET-TOPOLOGY-2026-12-31.md` — multiple level-set boundaries and topology change in a synthetic scalar field.
- `docs/OMEGA-MULTIBOUNDARY-003-NOISE-ROBUSTNESS-2026-12-31.md` — noise sensitivity, filtering controls and boundary-count robustness.

- `docs/OMEGA-MULTIBOUNDARY-004-2D-LEVEL-SET-TOPOLOGY-2026-12-31.md` — 2D excursion-set components and split transition across thresholds and grid sizes.

- `docs/OMEGA-BOUNDARY-IDENTITY-005-MATERIAL-RESPONSE-2026-12-31.md` — compares boundary properties under three illustrative field-to-material-response mappings; records threshold and noise sensitivity. Synthetic model only.

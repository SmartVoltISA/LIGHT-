# Ω-FIELD — архив экспериментов

Дата фиксации: 2027-01-02  
Репозиторий: [SmartVoltISA/LIGHT-](https://github.com/SmartVoltISA/LIGHT-)

## Основной отчёт
- [OMEGA_FIELD_RESEARCH_LOG.md](./OMEGA_FIELD_RESEARCH_LOG.md) — исходная гипотеза, методика, результаты v0.1–v0.3, ограничения и следующий этап.

## Исходный код
- [omega_field_v01.py](./omega_field_v01.py) — синус-Гордон: бризер против 10 равномощных случайных контролей.
- [omega_field_v02.py](./omega_field_v02.py) — частотный проход, возмущения, многокомпонентные поля.
- [omega_field_v03.py](./omega_field_v03.py) — нелинейное уравнение Шрёдингера, фазовые режимы, солитонная валидация.
- [omega_field_v04.py](./omega_field_v04.py) — столкновения солитонов, сохранение профиля, фазовые режимы и численная сходимость.
- [omega_field_v05.py](./omega_field_v05.py) — устойчивость при локализованном внешнем воздействии.
- [omega_field_v06.py](./omega_field_v06.py) — высокоразрешающий повтор и одиночный контроль.
- [OMEGA_FIELD_V04_REPORT.md](./OMEGA_FIELD_V04_REPORT.md) — отчёт v0.4 и ограничения интерпретации.
- [OMEGA_FIELD_V05_REPORT.md](./OMEGA_FIELD_V05_REPORT.md) — предварительный скрининг v0.5.
- [OMEGA_FIELD_V06_REPORT.md](./OMEGA_FIELD_V06_REPORT.md) — сравнение одиночного и парного режимов v0.6.

Зависимости: Python 3, NumPy, Pandas, Matplotlib.

## Зафиксированные таблицы результатов
- [v0.1 результаты](./omega_field_v01_results.csv)
- [v0.2 многокомпонентное поле](./omega_field_v02_multifrequency_summary.csv)
- [v0.2 возмущения](./omega_field_v02_perturbation_summary.csv)
- [v0.2 численная сходимость](./omega_field_v02_convergence.csv)
- [v0.3 итоговая сводка](./omega_field_v03_final_summary.csv)
- [v0.3 проверка солитона](./omega_field_v03_soliton_validation.csv)
- [v0.4 идентичность профилей](./omega_field_v04_identity_results.csv)
- [v0.4 динамика столкновения](./omega_field_v04_collision_transients.csv)
- [v0.4 численная сходимость](./omega_field_v04_convergence.csv)
- [v0.5 внешнее воздействие](./omega_field_v05_external_perturbation.csv)
- [v0.6 высокоразрешающие контроли](./omega_field_v06_high_resolution_controls.csv)

Полные промежуточные массивы v0.2/v0.3 не включены в этот архив; их можно повторно получить запуском соответствующих скриптов. Графики также генерируются скриптами локально.

## Статус доказательности
Это численные эксперименты над конкретными нелинейными полевыми уравнениями. Они показывают свойства выбранных математических моделей, но не подтверждают, что реальная материя является универсальной непрерывной средой или что все физические тела образуются тем же механизмом.

## v0.7 — временная динамика
- [OMEGA_FIELD_V07_REPORT.md](./OMEGA_FIELD_V07_REPORT.md) — исправленная временная динамика и высокоразрешающий повтор.
- [omega_field_v07.py](./omega_field_v07.py) — исправленная схема Странга и трекинг.
- [omega_field_v07_summary.csv](./omega_field_v07_summary.csv) — основной прогон N=2048.
- [omega_field_v07_high_resolution_summary.csv](./omega_field_v07_high_resolution_summary.csv) — парный повтор N=4096.

## v0.8 — локальные компоненты и временной трекер
- [OMEGA_FIELD_V08_REPORT.md](./OMEGA_FIELD_V08_REPORT.md) — методика, результаты и ограничения трекера.
- [omega_field_v08.py](./omega_field_v08.py) — воспроизводимый код обнаружения и отслеживания локальных компонент.
- [omega_field_v08_summary.csv](./omega_field_v08_summary.csv) — сводка шести режимов.
- Полный временной CSV генерируется скриптом как `omega_field_v08_component_tracks.csv`.

## v0.9 — идентичность, история и отношения
- [OMEGA_FIELD_V09_REPORT.md](./OMEGA_FIELD_V09_REPORT.md) — аудит предварительного оператора идентичности.
- [omega_field_v09.py](./omega_field_v09.py) — обнаружение компонент, Hungarian matching и журнал отношений.
- [omega_field_v09_summary.csv](./omega_field_v09_summary.csv) — сводка шести режимов.

Полная история треков и журнал событий формируются запуском v0.9 локально.

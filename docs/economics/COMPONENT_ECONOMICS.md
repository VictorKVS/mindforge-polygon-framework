# FATHER-ECON-CMP-001 — Экономика компонентов

v0.1 | PROPOSED | 2026-12-23

Связь: [экономика архитектуры](ARCHITECTURE_ECONOMICS.md).

Источники: Barry Boehm, Software Engineering Economics (1981); Kaplan & Anderson, Time-Driven Activity-Based Costing (2007); Lisa Ellram, Total Cost of Ownership (1995); [FinOps Workload Placement](https://www.finops.org/framework/capabilities/architecting-workload-placement/); [Unit Economics](https://framework.finops.org/framework/capabilities/unit-economics/). Страницы книг требуют сверки.

## Сценарная оценка трудоёмкости

Все числа — экспертные предположения для планирования, не рыночные данные. BUILD — реализация до квалификации; выбранный путь — реализация или интеграция; Q — одинаковый условный резерв квалификации для обоих вариантов. Ставка 1500 RUB/h условная. Не включает управление, общую интеграцию, эксплуатацию и налоги.

| CMP | Компонент | BUILD, ч | Выбранный путь, ч | Q, ч |
|---|---|---:|---:|---:|
| CMP-01 | API Gateway | 40 | 12 | 8 |
| CMP-02 | Experiment Manager | 100 | 30 | 16 |
| CMP-03 | Scenario Engine | 80 | 24 | 12 |
| CMP-04 | ZERO AGENT | 40 | 40 | 12 |
| CMP-05 | Adapter Engine | 80 | 32 | 16 |
| CMP-06 | Sandbox Manager | 120 | 40 | 24 |
| CMP-07 | Measurement Engine | 100 | 32 | 20 |
| CMP-08 | Calibration Engine | 80 | 32 | 20 |
| CMP-09 | Evidence Engine | 80 | 32 | 20 |
| CMP-10 | Report Engine | 60 | 20 | 12 |
| CMP-11 | Security Lab | 160 | 48 | 32 |
| CMP-12 | Quality Lab | 120 | 40 | 24 |
| CMP-13 | Research Engine | 120 | 40 | 24 |
| CMP-14 | Algorithm Lab | 120 | 40 | 24 |
| CMP-15 | Knowledge Engine | 160 | 48 | 32 |
| CMP-16 | Economics Engine | 120 | 64 | 24 |
| CMP-17 | Maturity Engine | 60 | 60 | 16 |
| CMP-18 | Observability Engine | 100 | 32 | 16 |
| CMP-19 | Portfolio Engine | 80 | 32 | 16 |
| CMP-20 | Order Management | 100 | 48 | 20 |
| Итого | | 1920 | 746 | 388 |

## Кандидаты
CMP01 FastAPI; 02 MLflow; 03 Pytest/Hypothesis; 04 собственный ZERO; 05 Pydantic/HTTPX; 06 Docker/KVM; 07 psutil/SciPy; 08 SciPy; 09 Cosign/in-toto; 10 Jinja2; 11 Promptfoo/garak; 12 Inspect AI/RAGAS; 13 MLflow/Mesa; 14 Optuna; 15 ALINA/Qdrant; 16 OpenCost/FATHER; 17 FATHER; 18 Prometheus/Grafana; 19 Presentation Lab; 20 FastAPI/PostgreSQL.

Репозитории: [FastAPI](https://github.com/fastapi/fastapi), [MLflow](https://github.com/mlflow/mlflow), [Pytest](https://github.com/pytest-dev/pytest), [SciPy](https://github.com/scipy/scipy), [Promptfoo](https://github.com/promptfoo/promptfoo), [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai), [Optuna](https://github.com/optuna/optuna), [OpenCost](https://github.com/opencost/opencost). Лицензии, версии и совместимость не проверены.

## Формулы
ECON-F037: Cdev = (Himplementation + Hqualification) * rate. TDABC, адаптация FATHER.
ECON-F038: PV-TCO = I + sum(O_t/(1+r)^t) + X/(1+r)^T. TCO и дисконтирование; r > -1, согласованный период, без двойного учёта.
ECON-F039: Savings = Cbuild - Cselected. Только сопоставимый объём требований.

## Ворота зрелости
M3: минимальный ZERO, сценарии, измерение, evidence. M4: локальный MVP, API, адаптеры, калибровка, отчёт, базовый учёт затрат. M5: квалификация и CI. M6: платный пилот только после согласования бюджета. M7–M9: масштабирование по измеренной нагрузке. Не устанавливать все кандидаты одновременно.

## Испытания
ECON-CMP-TEST-001: учёт фактических часов по компонентам; 002: сравнение build/reuse на одинаковых требованиях; 003: лицензии и SBOM; 004: стоимость принятого результата; 005: чувствительность к тарифам и трудоёмкости. Сохранять ADR, evidence, версии, фактические расходы и отклонения. Статус: испытания не выполнены.

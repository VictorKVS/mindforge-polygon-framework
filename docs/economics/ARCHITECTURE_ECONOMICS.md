# FATHER POLYGON — Экономика архитектуры

ID: FATHER-ECON-ARCH-001 | v0.1 | PROPOSED | 2026-12-23

## Основания
- [FinOps Unit Economics](https://framework.finops.org/framework/capabilities/unit-economics/)
- [Workload Placement](https://www.finops.org/framework/capabilities/architecting-workload-placement/)
- [FOCUS](https://focus.finops.org/what-is-focus/)
- Boehm, Software Engineering Economics (1981); Kaplan & Anderson, Time-Driven Activity-Based Costing (2007); Ellram, Total Cost of Ownership (1995); Keeney & Raiffa, Decisions with Multiple Objectives (1976). Страницы требуют сверки.

## Уровни зрелости
| Уровень | Развёртывание | Экономический критерий |
|---|---|---|
| M0–M2 | Исследование и проект | Спрос, TCO, альтернативы |
| M3 | Локальный Python | Проверка гипотез без аренды |
| M4 | Docker Compose | Воспроизводимость, стоимость поставки |
| M5 | CI/CD | Стоимость дефектов, квалификация |
| M6 | VPS, hybrid, on-premise | Согласованный бюджет пилота |
| M7 | Коммерческая платформа | Подтверждённая удельная экономика |
| M8–M9 | Kubernetes, private/hybrid cloud | Обоснованная масштабируемость и надёжность |

## Тарифы
Источник: [Selectel GPU](https://selectel.ru/services/cloud/servers/gpu/), проверка 2026-12-23, опубликованные цены с НДС 22%, RUB/h. GTX1080 33.09; T4 58.83; L4 69.52; A5000 80.05; A100 244.28. Конфигурации не эквивалентны; хранение и трафик отдельно. [VM](https://selectel.ru/services/cloud/servers/vm/) от 948.50 RUB/month. [Yandex](https://yandex.cloud/ru/docs/compute/pricing), [AWS](https://calculator.aws/), [Azure](https://azure.microsoft.com/en-us/pricing/calculator/), [GCP](https://cloud.google.com/products/calculator). Тарифы других поставщиков не зафиксированы.

## Формулы — инженерные адаптации FATHER
| ID | Формула | Ограничения |
|---|---|---|
| F027 | Ccloud = sum(q_i * p_i) | Согласованные единицы и период |
| F028 | Cmigration = Clabor + Ctransfer + Cparallel + Cvalidation | Без двойного учёта |
| F029 | Creuse = Csearch + Caudit + Cadapt + Ctest + Clicense | Добавить сопровождение для TCO |
| F030 | DeltaC = Cbuild - Creuse | Одинаковый объём требований |
| F031 | U = Hbusy / Hpaid | Hpaid > 0 |
| F032 | Ceffective = Phour / U | U > 0, постоянный тариф |
| F033 | Cidle = Phour * (Hpaid - Hbusy) | Постоянный тариф |
| F034 | EMV = sum(p_i * V_i) | Взаимоисключающие полные сценарии |
| F035 | Cdowntime = Tdown * Rloss + Crecovery | Без двойного учёта |
| F036 | Clockin = Cexit + Cretraining + Crewrite | Уточнить границы затрат |

## Build vs Buy vs Reuse
Кандидаты: [Pytest](https://github.com/pytest-dev/pytest), [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai), [Promptfoo](https://github.com/promptfoo/promptfoo), [Optuna](https://github.com/optuna/optuna), [SciPy](https://github.com/scipy/scipy), [MLflow](https://github.com/mlflow/mlflow), [Mesa](https://github.com/projectmesa/mesa), [OpenCost](https://github.com/opencost/opencost), [OpenTelemetry](https://github.com/open-telemetry), [OpenTofu](https://github.com/opentofu/opentofu), [Argo CD](https://github.com/argoproj/argo-cd). Лицензии, версии и пригодность требуют квалификации. Пример: 80 часов разработки против 20 интеграции + 8 аудита при 1500 RUB/h: 120000 против 42000 RUB, условная экономия 78000 RUB, 65%. Не фактический результат.

## Критерии решения
Сначала обязательные требования безопасности, качества, юрисдикции и сроков; затем TCO, стоимость принятого результата, NPV, стоимость миграции, риски, чувствительность к тарифам. Не повышать зрелость только из-за смены инфраструктуры. Локальный режим по умолчанию; облачные расходы только после согласования. Сохранять baseline, тарифы, версии, результаты, ADR, ограничения и evidence. Проверка: сравнение одинаковых задач, учёт всех повторов, труда, хранения, сети, простоя и выхода из платформы. Источники и формулы не квалифицированы программно.

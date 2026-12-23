# FATHER-ECON-MARKET-001 — Конкурентная экономика

v0.1 | PROPOSED | 2026-12-23

[Коммерческая экономика](COMMERCIAL_ECONOMICS.md)

## Источники и метод
Porter, Competitive Strategy (1980); Camp, Benchmarking (1989); Kotler & Keller, Marketing Management; Ries, The Lean Startup (2011). Страницы требуют сверки. Разделять опубликованные цены, заявления, финансовую отчётность, измерения и гипотезы.

## Тарифы
| Продукт | Бесплатный уровень | Платный вход | Источник |
|---|---|---|---|
| Promptfoo | Community, 10000 probes/month | Custom | [Pricing](https://www.promptfoo.dev/pricing/) |
| Langfuse | 50000 units/month | USD29/month | [Сравнение](https://langfuse.com/compare/langsmith) |
| LangSmith | 5000 base traces/month | USD39/seat/month | [MLflow comparison](https://mlflow.org/articles/braintrust-vs-langsmith-vs-langfuse-agent-observability/) |
| Braintrust | Starter | USD249/month | [MLflow comparison](https://mlflow.org/articles/braintrust-vs-langsmith-vs-langfuse-agent-observability/) |
| MLflow | Open source | Собственная инфраструктура | [MLflow](https://mlflow.org/) |

Тарифы LangSmith и Braintrust получены из сравнительного материала MLflow с датой цен 2026-11-05, а не непосредственно из тарифных страниц. Единицы различны; цены не являются полным TCO. Перед покупкой перепроверить.

## Promptfoo
[Пресс-центр](https://www.promptfoo.dev/press/) заявляет 300000+ разработчиков и принадлежность OpenAI. [Объявление OpenAI от 2026-03-09](https://openai.com/index/openai-to-acquire-promptfoo/) заявляет использование более чем 25% Fortune 500. Это заявления компаний, не аудированная выручка. Цена сделки и финансовые показатели не установлены.

## Дифференциация
Гипотеза: интеграция независимой калибровки, RTM, evidence, стоимости принятого результата, локального исполнения и исследовательских процессов. Не заявлять уникальность до сравнительных испытаний. Использовать готовые инструменты через квалифицированные адаптеры.

## Экономические формулы
F055 Cnormalized=(subscription+usage+inference+infra+labor)/accepted_results, знаменатель >0, одинаковая нагрузка.
F056 TAM=N_total*annual_spend; F057 SAM=N_eligible*annual_spend; при неоднородности суммировать сегменты.
F058 SOM_orders=min(qualified_leads*conversion, floor(available_hours/hours_per_order)); ожидаемые продажи ограничены мощностью. F059 SOM_revenue=SOM_orders*price. Методы: bottom-up market sizing и unit economics, адаптации FATHER.

## Сценарий мощности
10 часов/нед *46 недель =460 часов/год. При 15 часах на заказ максимум 30 заказов, 900000 RUB выручки при цене 30000 RUB. Это верхняя граница без времени на продажи и разработку, не прогноз. При 50% времени на исполнение максимум 15 заказов, 450000 RUB. TAM/SAM неизвестны.

## Проверка
Собрать 20 конкурентов, российские цены, 10 сопоставимых предложений услуг, интервью, оплаченные пилоты, официальную отчётность при наличии. Отдельно фиксировать неизвестные показатели. Проверить лицензии, одинаковые сценарии, стоимость принятого результата. Статус PROPOSED; испытаний нет.
# FATHER-ECON-MATH-001 — восстановленный реестр F001–F026

v1.0-draft | PROPOSED | 2026-12-23

Восстановление по ранее согласованным проектным описаниям, не побайтовая копия Word. Все примеры являются контрольными ожиданиями, не результатами испытаний. Источники и страницы требуют сверки. Денежные величины в одной валюте; неизвестное не равно нулю; знаменатели положительны; категории затрат не пересекаются. Для статистики соблюдать допущения метода.

| ID | Метод | Формула | Источник / адаптация | Контрольный пример |
|---|---|---|---|---|
| ECON-F001 | Token cost | (Tin*Pin+Tout*Pout)/1e6 | FrugalGPT; tariff arithmetic | 1000*100/1e6+500*400/1e6=0.3 |
| ECON-F002 | Extended usage | sum(Tk*Pk/1e6)+tools | FATHER adaptation; FinOps | 0.3+0.2=0.5 |
| ECON-F003 | Agent cost | sum(call costs)+infra+labor | Kaplan & Cooper, Cost & Effect | 2+3+5=10 |
| ECON-F004 | TDABC | capacity_cost/practical_hours * activity_hours | Kaplan & Anderson, TDABC | 180000/120*16=24000 |
| ECON-F005 | Energy | integral(P watts dt seconds)/3.6e6 * tariff | Alexander & Sadiku, Fundamentals of Electric Circuits | 220*3600/3.6e6*7=1.54 |
| ECON-F006 | Depreciation | (purchase-residual)/useful_hours | IAS 16 adaptation | (60000-10000)/10000=5 |
| ECON-F007 | Total task cost | sum(nonoverlapping cost categories) | Kaplan & Cooper; TDABC | 2+3+5=10 |
| ECON-F008 | Accepted result cost | total_cost/accepted_count | FATHER; FinOps | 8000/700=11.428571 |
| ECON-F009 | Token efficiency | accepted_count*1e6/tokens | FATHER derived | 100*1e6/2000000=50 |
| ECON-F010 | Retries | E[K]=1/p; bounded=(1-(1-p)^m)/p | Sheldon Ross, A First Course in Probability | p=.5,m=2 =>1.5 |
| ECON-F011 | Routing | min cost subject to quality/security/time/budget | Boyd & Vandenberghe; FrugalGPT; RouteLLM | feasible costs 4,8 =>4 |
| ECON-F012 | Cascade | C1+(1-p1)*C2+Ceval | FrugalGPT adaptation | 1+.2*15=4 without evaluator cost |
| ECON-F013 | TCO | initial+operations+retirement-residual | Lisa Ellram, Total Cost of Ownership (1995) | 100+30+10-5=135 |
| ECON-F014 | NPV | sum(CFt/(1+r)^t), t=0..T | Brealey Myers Allen | -100+110/1.1=0 |
| ECON-F015 | ROI | (benefit-cost)/cost | Brealey Myers Allen; adaptation | (120-100)/100=.2 |
| ECON-F016 | Break-even | fixed/(price-variable) | Horngren et al., Cost Accounting | 60000/7500=8 |
| ECON-F017 | Payback | investment/constant positive net cash flow | Brealey Myers Allen | 300000/100000=3 years |
| ECON-F018 | Savings | baseline-new; ratio=(baseline-new)/baseline | FATHER; TDABC | 100-80=20;20% |
| ECON-F019 | Time savings | baseline_hours-new_hours incl verification | TDABC adaptation | 24-10=14 |
| ECON-F020 | Mean | sum(x)/n | Montgomery, Design and Analysis of Experiments | 1,2,3 =>2 |
| ECON-F021 | Sample SD | sqrt(sum((x-mean)^2)/(n-1)) | Montgomery | 1,2,3 =>1 |
| ECON-F022 | t interval | mean +/- tcrit*s/sqrt(n) | Montgomery; Gosset | n=4,s=2,mean=10,tcrit=3.182 =>[6.818,13.182] |
| ECON-F023 | Paired t | mean(d)/(sd(d)/sqrt(n)) | Montgomery | d=1,2,3 =>3.4641 |
| ECON-F024 | Forecast error | MAE=mean(abs(e)); RMSE=sqrt(mean(e^2)) | Hyndman & Athanasopoulos | e=1,-3 =>2,sqrt(5) |
| ECON-F025 | Throughput | output_tokens*1e9/duration_ns | Ollama API; derived | 100/2 seconds=50 |
| ECON-F026 | Energy efficiency | tokens/Wh | FATHER derived | 1000/10=100 |

## Источники
- [FrugalGPT](https://arxiv.org/abs/2305.05176), Chen, Zaharia, Zou.
- [RouteLLM](https://arxiv.org/abs/2406.18665), Ong et al.
- [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/), Boyd, Vandenberghe.
- [Forecasting: Principles and Practice](https://otexts.com/fpp3/), Hyndman, Athanasopoulos.
- [FinOps Unit Economics](https://framework.finops.org/framework/capabilities/unit-economics/).
- [NIST Engineering Statistics](https://www.itl.nist.gov/div898/handbook/).
- [Ollama API](https://docs.ollama.com/api/generate).

## Квалификация
Каждая формула требует единиц, области определения, точной страницы/DOI, функции, теста, evidence и статуса. F001–003 token_accounting; F004 tdabc; F005–006 resource_cost; F007–009 unit_economics; F010 retry_economics; F011–012 economic_router; F013–019 investment_analysis; F020–023 economic_statistics; F024 cost_forecast; F025–026 inference_metrics. Все функции плановые. NOT_TESTED. Связь CMP-16, FR-044–053 предварительная.
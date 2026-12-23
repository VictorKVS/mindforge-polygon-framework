# FATHER-ECON-RTM-001 — Единый реестр математических методов

v1.0-draft | PROPOSED | 2026-12-23

67 идентификаторов, 7 исходных документов. Ниже исходные формулировки без изменения; строки с несколькими формулами повторяются для трассировки. Все функции и тесты плановые, NOT_TESTED. Точные научные страницы и индивидуальные требования требуют сверки. CMP-16, FR-044–053 — предварительная связь, не полная RTM.

## ECON-F001
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F001 | Token cost | (Tin*Pin+Tout*Pout)/1e6 | FrugalGPT; tariff arithmetic | 1000*100/1e6+500*400/1e6=0.3 |`
- Модуль: `token_accounting.py`
- Паспорт: ALG-ECON-001
- Испытание: TEST-ECON-001
- Evidence: отсутствует; NOT_TESTED

## ECON-F002
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F002 | Extended usage | sum(Tk*Pk/1e6)+tools | FATHER adaptation; FinOps | 0.3+0.2=0.5 |`
- Модуль: `token_accounting.py`
- Паспорт: ALG-ECON-002
- Испытание: TEST-ECON-002
- Evidence: отсутствует; NOT_TESTED

## ECON-F003
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F003 | Agent cost | sum(call costs)+infra+labor | Kaplan & Cooper, Cost & Effect | 2+3+5=10 |`
- Модуль: `token_accounting.py`
- Паспорт: ALG-ECON-003
- Испытание: TEST-ECON-003
- Evidence: отсутствует; NOT_TESTED

## ECON-F004
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F004 | TDABC | capacity_cost/practical_hours * activity_hours | Kaplan & Anderson, TDABC | 180000/120*16=24000 |`
- Модуль: `tdabc.py`
- Паспорт: ALG-ECON-004
- Испытание: TEST-ECON-004
- Evidence: отсутствует; NOT_TESTED

## ECON-F005
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F005 | Energy | integral(P watts dt seconds)/3.6e6 * tariff | Alexander & Sadiku, Fundamentals of Electric Circuits | 220*3600/3.6e6*7=1.54 |`
- Модуль: `resource_cost.py`
- Паспорт: ALG-ECON-005
- Испытание: TEST-ECON-005
- Evidence: отсутствует; NOT_TESTED

## ECON-F006
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F006 | Depreciation | (purchase-residual)/useful_hours | IAS 16 adaptation | (60000-10000)/10000=5 |`
- Модуль: `resource_cost.py`
- Паспорт: ALG-ECON-006
- Испытание: TEST-ECON-006
- Evidence: отсутствует; NOT_TESTED

## ECON-F007
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F007 | Total task cost | sum(nonoverlapping cost categories) | Kaplan & Cooper; TDABC | 2+3+5=10 |`
- Модуль: `unit_economics.py`
- Паспорт: ALG-ECON-007
- Испытание: TEST-ECON-007
- Evidence: отсутствует; NOT_TESTED

## ECON-F008
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F008 | Accepted result cost | total_cost/accepted_count | FATHER; FinOps | 8000/700=11.428571 |`
- Модуль: `unit_economics.py`
- Паспорт: ALG-ECON-008
- Испытание: TEST-ECON-008
- Evidence: отсутствует; NOT_TESTED

## ECON-F009
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F009 | Token efficiency | accepted_count*1e6/tokens | FATHER derived | 100*1e6/2000000=50 |`
- Модуль: `unit_economics.py`
- Паспорт: ALG-ECON-009
- Испытание: TEST-ECON-009
- Evidence: отсутствует; NOT_TESTED

## ECON-F010
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F010 | Retries | E[K]=1/p; bounded=(1-(1-p)^m)/p | Sheldon Ross, A First Course in Probability | p=.5,m=2 =>1.5 |`
- Модуль: `retry_economics.py`
- Паспорт: ALG-ECON-010
- Испытание: TEST-ECON-010
- Evidence: отсутствует; NOT_TESTED

## ECON-F011
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F011 | Routing | min cost subject to quality/security/time/budget | Boyd & Vandenberghe; FrugalGPT; RouteLLM | feasible costs 4,8 =>4 |`
- Модуль: `economic_router.py`
- Паспорт: ALG-ECON-011
- Испытание: TEST-ECON-011
- Evidence: отсутствует; NOT_TESTED

## ECON-F012
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F012 | Cascade | C1+(1-p1)*C2+Ceval | FrugalGPT adaptation | 1+.2*15=4 without evaluator cost |`
- Модуль: `economic_router.py`
- Паспорт: ALG-ECON-012
- Испытание: TEST-ECON-012
- Evidence: отсутствует; NOT_TESTED

## ECON-F013
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F013 | TCO | initial+operations+retirement-residual | Lisa Ellram, Total Cost of Ownership (1995) | 100+30+10-5=135 |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-013
- Испытание: TEST-ECON-013
- Evidence: отсутствует; NOT_TESTED

## ECON-F014
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F014 | NPV | sum(CFt/(1+r)^t), t=0..T | Brealey Myers Allen | -100+110/1.1=0 |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-014
- Испытание: TEST-ECON-014
- Evidence: отсутствует; NOT_TESTED

## ECON-F015
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F015 | ROI | (benefit-cost)/cost | Brealey Myers Allen; adaptation | (120-100)/100=.2 |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-015
- Испытание: TEST-ECON-015
- Evidence: отсутствует; NOT_TESTED

## ECON-F016
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F016 | Break-even | fixed/(price-variable) | Horngren et al., Cost Accounting | 60000/7500=8 |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-016
- Испытание: TEST-ECON-016
- Evidence: отсутствует; NOT_TESTED

## ECON-F017
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F017 | Payback | investment/constant positive net cash flow | Brealey Myers Allen | 300000/100000=3 years |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-017
- Испытание: TEST-ECON-017
- Evidence: отсутствует; NOT_TESTED

## ECON-F018
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F018 | Savings | baseline-new; ratio=(baseline-new)/baseline | FATHER; TDABC | 100-80=20;20% |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-018
- Испытание: TEST-ECON-018
- Evidence: отсутствует; NOT_TESTED

## ECON-F019
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F019 | Time savings | baseline_hours-new_hours incl verification | TDABC adaptation | 24-10=14 |`
- Модуль: `investment_analysis.py`
- Паспорт: ALG-ECON-019
- Испытание: TEST-ECON-019
- Evidence: отсутствует; NOT_TESTED

## ECON-F020
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F020 | Mean | sum(x)/n | Montgomery, Design and Analysis of Experiments | 1,2,3 =>2 |`
- Модуль: `economic_statistics.py`
- Паспорт: ALG-ECON-020
- Испытание: TEST-ECON-020
- Evidence: отсутствует; NOT_TESTED

## ECON-F021
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F021 | Sample SD | sqrt(sum((x-mean)^2)/(n-1)) | Montgomery | 1,2,3 =>1 |`
- Модуль: `economic_statistics.py`
- Паспорт: ALG-ECON-021
- Испытание: TEST-ECON-021
- Evidence: отсутствует; NOT_TESTED

## ECON-F022
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F022 | t interval | mean +/- tcrit*s/sqrt(n) | Montgomery; Gosset | n=4,s=2,mean=10,tcrit=3.182 =>[6.818,13.182] |`
- Модуль: `economic_statistics.py`
- Паспорт: ALG-ECON-022
- Испытание: TEST-ECON-022
- Evidence: отсутствует; NOT_TESTED

## ECON-F023
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F023 | Paired t | mean(d)/(sd(d)/sqrt(n)) | Montgomery | d=1,2,3 =>3.4641 |`
- Модуль: `economic_statistics.py`
- Паспорт: ALG-ECON-023
- Испытание: TEST-ECON-023
- Evidence: отсутствует; NOT_TESTED

## ECON-F024
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F024 | Forecast error | MAE=mean(abs(e)); RMSE=sqrt(mean(e^2)) | Hyndman & Athanasopoulos | e=1,-3 =>2,sqrt(5) |`
- Модуль: `cost_forecast.py`
- Паспорт: ALG-ECON-024
- Испытание: TEST-ECON-024
- Evidence: отсутствует; NOT_TESTED

## ECON-F025
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F025 | Throughput | output_tokens*1e9/duration_ns | Ollama API; derived | 100/2 seconds=50 |`
- Модуль: `inference_metrics.py`
- Паспорт: ALG-ECON-025
- Испытание: TEST-ECON-025
- Evidence: отсутствует; NOT_TESTED

## ECON-F026
- [Исходный документ](../mathematics/ECONOMIC_MATHEMATICAL_MODEL.md)
- Исходное описание: `| ECON-F026 | Energy efficiency | tokens/Wh | FATHER derived | 1000/10=100 |`
- Модуль: `inference_metrics.py`
- Паспорт: ALG-ECON-026
- Испытание: TEST-ECON-026
- Evidence: отсутствует; NOT_TESTED

## ECON-F027
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F027 | Ccloud = sum(q_i * p_i) | Согласованные единицы и период |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-027
- Испытание: TEST-ECON-027
- Evidence: отсутствует; NOT_TESTED

## ECON-F028
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F028 | Cmigration = Clabor + Ctransfer + Cparallel + Cvalidation | Без двойного учёта |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-028
- Испытание: TEST-ECON-028
- Evidence: отсутствует; NOT_TESTED

## ECON-F029
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F029 | Creuse = Csearch + Caudit + Cadapt + Ctest + Clicense | Добавить сопровождение для TCO |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-029
- Испытание: TEST-ECON-029
- Evidence: отсутствует; NOT_TESTED

## ECON-F030
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F030 | DeltaC = Cbuild - Creuse | Одинаковый объём требований |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-030
- Испытание: TEST-ECON-030
- Evidence: отсутствует; NOT_TESTED

## ECON-F031
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F031 | U = Hbusy / Hpaid | Hpaid > 0 |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-031
- Испытание: TEST-ECON-031
- Evidence: отсутствует; NOT_TESTED

## ECON-F032
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F032 | Ceffective = Phour / U | U > 0, постоянный тариф |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-032
- Испытание: TEST-ECON-032
- Evidence: отсутствует; NOT_TESTED

## ECON-F033
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F033 | Cidle = Phour * (Hpaid - Hbusy) | Постоянный тариф |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-033
- Испытание: TEST-ECON-033
- Evidence: отсутствует; NOT_TESTED

## ECON-F034
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F034 | EMV = sum(p_i * V_i) | Взаимоисключающие полные сценарии |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-034
- Испытание: TEST-ECON-034
- Evidence: отсутствует; NOT_TESTED

## ECON-F035
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F035 | Cdowntime = Tdown * Rloss + Crecovery | Без двойного учёта |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-035
- Испытание: TEST-ECON-035
- Evidence: отсутствует; NOT_TESTED

## ECON-F036
- [Исходный документ](../ARCHITECTURE_ECONOMICS.md)
- Исходное описание: `| F036 | Clockin = Cexit + Cretraining + Crewrite | Уточнить границы затрат |`
- Модуль: `cloud_economics.py`
- Паспорт: ALG-ECON-036
- Испытание: TEST-ECON-036
- Evidence: отсутствует; NOT_TESTED

## ECON-F037
- [Исходный документ](../COMPONENT_ECONOMICS.md)
- Исходное описание: `ECON-F037: Cdev = (Himplementation + Hqualification) * rate. TDABC, адаптация FATHER.`
- Модуль: `component_economics.py`
- Паспорт: ALG-ECON-037
- Испытание: TEST-ECON-037
- Evidence: отсутствует; NOT_TESTED

## ECON-F038
- [Исходный документ](../COMPONENT_ECONOMICS.md)
- Исходное описание: `ECON-F038: PV-TCO = I + sum(O_t/(1+r)^t) + X/(1+r)^T. TCO и дисконтирование; r > -1, согласованный период, без двойного учёта.`
- Модуль: `component_economics.py`
- Паспорт: ALG-ECON-038
- Испытание: TEST-ECON-038
- Evidence: отсутствует; NOT_TESTED

## ECON-F039
- [Исходный документ](../COMPONENT_ECONOMICS.md)
- Исходное описание: `ECON-F039: Savings = Cbuild - Cselected. Только сопоставимый объём требований.`
- Модуль: `component_economics.py`
- Паспорт: ALG-ECON-039
- Испытание: TEST-ECON-039
- Evidence: отсутствует; NOT_TESTED

## ECON-F040
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F040 PM=A*Size^E*product(EM), E=B+0.01*sum(SF): COCOMO II; калибровка необходима.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-040
- Испытание: TEST-ECON-040
- Evidence: отсутствует; NOT_TESTED

## ECON-F041
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F041 Te=(To+4Tm+Tp)/6, sigma=(Tp-To)/6: PERT, приближённая модель.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-041
- Испытание: TEST-ECON-041
- Evidence: отсутствует; NOT_TESTED

## ECON-F042
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F042 Cemployee=Cgross+Cinsurance+Cequipment+Coverhead.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-042
- Испытание: TEST-ECON-042
- Evidence: отсутствует; NOT_TESTED

## ECON-F043
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F043 R=Cemployee/Hpractical, Hpractical>0.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-043
- Испытание: TEST-ECON-043
- Evidence: отсутствует; NOT_TESTED

## ECON-F044
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F044 Cteam=sum(H_i*R_i).`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-044
- Испытание: TEST-ECON-044
- Evidence: отсутствует; NOT_TESTED

## ECON-F045
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F045 Tmin>=Htotal/(N*Havailable), нижняя граница при однородных ресурсах.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-045
- Испытание: TEST-ECON-045
- Evidence: отсутствует; NOT_TESTED

## ECON-F046
- [Исходный документ](../TEAM_AND_DEVELOPMENT_ECONOMICS.md)
- Исходное описание: `F046 CPI=EV/AC, SPI=EV/PV, ненулевые знаменатели; EVM.`
- Модуль: `team_economics.py`
- Паспорт: ALG-ECON-046
- Испытание: TEST-ECON-046
- Evidence: отсутствует; NOT_TESTED

## ECON-F047
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F047 P=C/(1-m), 0<=m<1, целевая маржа.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-047
- Испытание: TEST-ECON-047
- Evidence: отсутствует; NOT_TESTED

## ECON-F048
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F048 Revenue=sum(q_i*p_i).`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-048
- Испытание: TEST-ECON-048
- Evidence: отсутствует; NOT_TESTED

## ECON-F049
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F049 CM=Revenue-VariableCost.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-049
- Испытание: TEST-ECON-049
- Evidence: отсутствует; NOT_TESTED

## ECON-F050
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F050 OperatingResult=CM-FixedCost.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-050
- Испытание: TEST-ECON-050
- Evidence: отсутствует; NOT_TESTED

## ECON-F051
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F051 Q_BE=ceil(FixedCost/(P-V)), P>V, однородная услуга.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-051
- Испытание: TEST-ECON-051
- Evidence: отсутствует; NOT_TESTED

## ECON-F052
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F052 CAC=AcquisitionCost/NewCustomers, NewCustomers>0.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-052
- Испытание: TEST-ECON-052
- Evidence: отсутствует; NOT_TESTED

## ECON-F053
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F053 LTV=sum(expected contribution_t/(1+r)^t), когортная модель.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-053
- Испытание: TEST-ECON-053
- Evidence: отсутствует; NOT_TESTED

## ECON-F054
- [Исходный документ](../COMMERCIAL_ECONOMICS.md)
- Исходное описание: `F054 Cash_t=Cash_(t-1)+Receipts_t-Payments_t.`
- Модуль: `commercial_economics.py`
- Паспорт: ALG-ECON-054
- Испытание: TEST-ECON-054
- Evidence: отсутствует; NOT_TESTED

## ECON-F055
- [Исходный документ](../MARKET_AND_COMPETITIVE_ECONOMICS.md)
- Исходное описание: `F055 Cnormalized=(subscription+usage+inference+infra+labor)/accepted_results, знаменатель >0, одинаковая нагрузка.`
- Модуль: `market_economics.py`
- Паспорт: ALG-ECON-055
- Испытание: TEST-ECON-055
- Evidence: отсутствует; NOT_TESTED

## ECON-F056
- [Исходный документ](../MARKET_AND_COMPETITIVE_ECONOMICS.md)
- Исходное описание: `F056 TAM=N_total*annual_spend; F057 SAM=N_eligible*annual_spend; при неоднородности суммировать сегменты.`
- Модуль: `market_economics.py`
- Паспорт: ALG-ECON-056
- Испытание: TEST-ECON-056
- Evidence: отсутствует; NOT_TESTED

## ECON-F057
- [Исходный документ](../MARKET_AND_COMPETITIVE_ECONOMICS.md)
- Исходное описание: `F056 TAM=N_total*annual_spend; F057 SAM=N_eligible*annual_spend; при неоднородности суммировать сегменты.`
- Модуль: `market_economics.py`
- Паспорт: ALG-ECON-057
- Испытание: TEST-ECON-057
- Evidence: отсутствует; NOT_TESTED

## ECON-F058
- [Исходный документ](../MARKET_AND_COMPETITIVE_ECONOMICS.md)
- Исходное описание: `F058 SOM_orders=min(qualified_leads*conversion, floor(available_hours/hours_per_order)); ожидаемые продажи ограничены мощностью. F059 SOM_revenue=SOM_orders*price. Методы: bottom-up market sizing и unit economics, адаптации FATHER.`
- Модуль: `market_economics.py`
- Паспорт: ALG-ECON-058
- Испытание: TEST-ECON-058
- Evidence: отсутствует; NOT_TESTED

## ECON-F059
- [Исходный документ](../MARKET_AND_COMPETITIVE_ECONOMICS.md)
- Исходное описание: `F058 SOM_orders=min(qualified_leads*conversion, floor(available_hours/hours_per_order)); ожидаемые продажи ограничены мощностью. F059 SOM_revenue=SOM_orders*price. Методы: bottom-up market sizing и unit economics, адаптации FATHER.`
- Модуль: `market_economics.py`
- Паспорт: ALG-ECON-059
- Испытание: TEST-ECON-059
- Evidence: отсутствует; NOT_TESTED

## ECON-F060
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F060 OP=q*(p-h*r-d)-F (управленческий учёт).`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-060
- Испытание: TEST-ECON-060
- Evidence: отсутствует; NOT_TESTED

## ECON-F061
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F061 p_BE=h*r+d+F/q, q>0.`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-061
- Испытание: TEST-ECON-061
- Evidence: отсутствует; NOT_TESTED

## ECON-F062
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F062 h_max=(p-d-F/q)/r, r>0.`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-062
- Испытание: TEST-ECON-062
- Evidence: отсутствует; NOT_TESTED

## ECON-F063
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F063 локальная чувствительность: dOP/dp=q; dOP/dh=-q*r; dOP/dr=-q*h; dOP/dq=p-h*r-d; dOP/dd=-q; dOP/dF=-1.`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-063
- Испытание: TEST-ECON-063
- Evidence: отсутствует; NOT_TESTED

## ECON-F064
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F064 P_loss_hat=sum(1[OP_i<0])/N (Monte Carlo).`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-064
- Испытание: TEST-ECON-064
- Evidence: отсутствует; NOT_TESTED

## ECON-F065
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F065 E_loss_hat=sum(max(0,-OP_i))/N.`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-065
- Испытание: TEST-ECON-065
- Evidence: отсутствует; NOT_TESTED

## ECON-F066
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F066 quantile_alpha(OP) (эмпирический квантиль).`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-066
- Испытание: TEST-ECON-066
- Evidence: отсутствует; NOT_TESTED

## ECON-F067
- [Исходный документ](../FINANCIAL_SENSITIVITY_AND_RISK_MODEL.md)
- Исходное описание: `F067 Sobol S_i=Var(E[Y|X_i])/Var(Y), независимые входы, ненулевая дисперсия (Saltelli et al.).`
- Модуль: `risk_engine.py`
- Паспорт: ALG-ECON-067
- Испытание: TEST-ECON-067
- Evidence: отсутствует; NOT_TESTED

## Правила квалификации
Проверить единицы, область определения, точный источник, контрольный пример, граничные случаи, независимую проверку. F016 и F051, F030 и F039, F050 и F060 — близкие методы, использовать общую реализацию при совпадении контрактов. MVP: F001, F004, F005, F007, F008, F025; остальные по потребности. F008 относится к EM3, необязателен для EM2. Денежные расчёты Decimal, неизвестные значения явно, не ноль. F058 — ожидаемый объём, не гарантированное целое число продаж.

# INTERNAL_SCOUT — предварительный реестр

[Идея](../concept/IDEA_CONTRACT.md) · [Программа исследований](Research_Agenda.md) · [Главная](../../README.md)

23.12.2026 · **PARTIAL / DOCUMENTED**. Первый обзор, не полный REUSE_MATRIX и не квалификация.

| ID | Источник (закреплённая версия) | Документировано | Решение-кандидат / пробел |
|---|---|---|---|
| SC-001 | [IDEA+ (22621e1)](https://github.com/VictorKVS/FATHER_CODEX/blob/22621e142547a76fcadbe8f42bd2a8249b293f69/docs/protocols/FATHER_IDEA_PLUS_PROTOCOL_V1.md) | IDEA → SCOUT → feasibility → qualification | ADAPT документа; автоматизация не подтверждена |
| SC-002 | [Cost Engineering (22621e1)](https://github.com/VictorKVS/FATHER_CODEX/blob/22621e142547a76fcadbe8f42bd2a8249b293f69/docs/protocols/FATHER_COST_ENGINEERING_PROTOCOL_V1.md) | TCO, cost per qualified result, лимиты | ADAPT формул; измерители и тарифы не проверены |
| SC-003 | [Evaluation Lab (905b008)](https://github.com/VictorKVS/FATHER-Universal-AI-Engine/blob/905b0088b3f1759bf1a9ab144f616cf4f12e2f7b/docs/05_EVALUATION_AND_METRICS.md) | Метрики, контракт метрики, повторяемость | ADAPT методики; исполняемый контур не подтверждён |
| SC-004 | [ALINA (9c5a289)](https://github.com/VictorKVS/ALINA-OTUS-AI-ARCHITECT-2026/blob/9c5a289fea5d0b582bb9cc701bef1eb138782c02/README.md) | Описание MVP M1, источников, Studio, целевой архитектуры | RESEARCH адаптера; проверить код, контракты, лицензии, evidence |
| SC-005 | [Engineering Competency Lab (fd02197)](https://github.com/VictorKVS/FATHER-Engineering-Competency-Lab/blob/fd021970cb5490c791f490ec52cc0ea87bfa4b86/README.md) | Цикл учебного эксперимента и ID артефактов | ADAPT описания; в README — PRE-EXPERIMENT |

Проверка MindForge: [main @ 2c2f003](https://github.com/VictorKVS/mindforge-polygon-framework/tree/2c2f0031d07a96176164d8ddf7d7987fc39d5395). 13 пустых Markdown-документов, .gitignore, исходный код и README отсутствовали. Локальные диски не проверены.

## Следующая итерация

Найти UAG-SANDBOX, Agent Fabric, компоненты POLYGON и испытательные стенды в связанных репозиториях и предоставленных локальных материалах. Для каждого кандидата проверить путь кода, commit/tag, контракт API/данных, зависимости, лицензию, тесты, evidence, требования ИБ, стоимость адаптации. Присвоить REUSE лишь при подтверждённой совместимости и квалификации для сценария. Уточнить границы: Universal AI Engine — оркестрация, Polygon — независимое испытание.

## Итерация 27.12.2026

[Инвентаризация восьми репозиториев и агентного каталога](REPOSITORY_INVENTORY.md). Кандидат ядра — Competency Lab, изучены контракт, AgentZoo и release manifest; пригодность не подтверждена. [Реестр классов](../../agents/README.md). Не изменяем исходные проекты.

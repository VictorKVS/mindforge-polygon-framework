# Учебная лаборатория CH02 — архитектура агента

[Проектирование, паспорта, схемы](../../DOCS/education/CH02_DESIGN.md) · [Дневник](../../DOCS/diaries/CH02_DESIGN_DIARY.md) · [Результаты](EVIDENCE.md)

Python 3.10+; только стандартная библиотека. Код и сценарии авторские, не копия примеров книги. Отдельная учебная лаборатория вне production. После получения актуальной ветки:
```powershell
Set-Location education/ch02
python core_controller.py
python hierarchical_agent.py
python policy_experiment.py
python -m unittest -v
```
Сначала читаем CMP-EDU-21, затем CMP-EDU-22, затем CMP-EDU-23 и тесты. Каждую функцию сопоставляем с паспортом. Не нужны Docker, Ollama, GPU и ключи API. Не запускайте произвольные чужие модули. Тесты здесь проверяют только синтетический пример.

Подробный [паспорт первого агента A0](../../DOCS/education/AGENT_A0_001_PASSPORT.md) — контекст, компоненты, алгоритм, последовательность, данные и RTM.

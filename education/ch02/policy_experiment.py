"""CMP-EDU-23 — Синтетический A/B-эксперимент, версия 0.1.
Источник: Poole & Mackworth, 3e, §2.3–2.4 (выбор функций, offline/online,
ответственность); NIST DOE: https://www.itl.nist.gov/div898/handbook/pmd/section3/pmd31.htm
Паспорт: DOCS/education/CH02_DESIGN.md, CMP-EDU-23.
A: реактивная политика; B: после зафиксированного отказа ожидает ещё такт.
Обе используют один контроль допуска. Сценарии — искусственные, не реальные
нагрузочные/ИБ-испытания. Не утверждаем превосходство B: возможна потеря качества.
Вход: закрытая последовательность синтетических наблюдений; выход: метрики.
"""
from dataclasses import dataclass, asdict
import json
from core_controller import Command, Percept, State, command


@dataclass(frozen=True)
class Case:
    authorized: bool
    available: bool


@dataclass(frozen=True)
class Metrics:
    planned: int
    accepted: int
    proposals: int
    denied: int
    waited: int

    @property
    def quality(self) -> float | None:
        return self.accepted / self.planned if self.planned else None


def run(cases: tuple[Case, ...], variant: str) -> Metrics:
    """Идентичные случаи и симулятор; только функция выбора меняется.
    Каждый случай является отдельной ожидаемой попыткой, включая DENY/WAIT.
    Последнее наблюдение об отказе используется B, но не A.
    """
    if variant not in ("A", "B"):
        raise ValueError("unknown variant")
    accepted = proposals = denied = waited = 0
    previous_failed = False
    for i, case in enumerate(cases):
        c = command(State(), Percept(i, f"job-{i}", case.authorized))
        if c is Command.DENY:
            denied += 1
            previous_failed = False
        elif variant == "B" and previous_failed:
            waited += 1
            previous_failed = False
        else:
            proposals += 1
            accepted += int(case.available)
            previous_failed = not case.available
    return Metrics(len(cases), accepted, proposals, denied, waited)


def compare(cases: tuple[Case, ...]) -> dict:
    """Парный набор фиксирован. Не проводить статистические выводы на 1 trace."""
    a, b = run(cases, "A"), run(cases, "B")
    delta = None if a.quality is None else b.quality - a.quality
    return {"A": {**asdict(a), "quality": a.quality},
            "B": {**asdict(b), "quality": b.quality},
            "delta_quality": delta,
            "scope": "SYNTHETIC_ILLUSTRATION_NOT_QUALIFICATION"}


if __name__ == "__main__":
    # Две ситуации: B экономит намерение при двух сбоях, но может пропустить успех.
    scenarios = {
        "persistent_failure": (Case(True, False), Case(True, False), Case(True, True)),
        "transient_failure": (Case(True, False), Case(True, True), Case(False, True)),
    }
    print(json.dumps({k: compare(v) for k, v in scenarios.items()}, indent=2))

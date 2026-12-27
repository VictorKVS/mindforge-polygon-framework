"""CMP-EDU-21 — Учебный контроллер очереди, версия 0.1.
Источник идеи: Poole & Mackworth, 3e (2023), §2.1, §2.1.1–2.1.3.
https://artint.info/3e/html/ArtInt3e.Ch2.S1.html
Паспорт: DOCS/education/CH02_DESIGN.md, CMP-EDU-21.
Назначение: отделить наблюдение P, память S, намерение C и факт исполнения.
Это оригинальный синтетический пример FATHER, не код и не перевод книги.
Вход: State, Percept. Выход: новое State и Command.
Инварианты: только последовательные события, остановка/запрет приоритетны,
команда не подтверждает результат. Нет сети, LLM, реальных инструментов.
Проверка: тесты T21-*; квалификация промышленного ядра не выполнялась.
"""
from dataclasses import dataclass
from enum import Enum


class Command(str, Enum):
    PROCESS = "PROCESS"
    WAIT = "WAIT"
    DENY = "DENY"
    STOP = "STOP"


@dataclass(frozen=True)
class Percept:
    """Снимок входа на очередном дискретном такте, не вся реальная среда."""
    tick: int
    job_id: str | None
    authorized: bool
    halted: bool = False

    def __post_init__(self):
        if type(self.tick) is not int or self.tick < 0:
            raise ValueError("invalid tick")
        if self.job_id is not None and (not isinstance(self.job_id, str) or not self.job_id.strip()):
            raise ValueError("invalid job_id")
        if type(self.authorized) is not bool or type(self.halted) is not bool:
            raise ValueError("invalid flags")


@dataclass(frozen=True)
class State:
    """В памяти только следующий ожидаемый такт и число принятых намерений."""
    next_tick: int = 0
    proposed: int = 0
    stopped: bool = False


def command(state: State, percept: Percept) -> Command:
    """Сначала обязательные ограничения, потом разрешённая задача.
    state — память до такта; percept — новое наблюдение.
    PROCESS означает намерение, а не факт исполнения.
    """
    if state.stopped or percept.halted:
        return Command.STOP
    if percept.job_id is None:
        return Command.WAIT
    if not percept.authorized:
        return Command.DENY
    return Command.PROCESS


def remember(state: State, percept: Percept) -> State:
    """Переход состояния без изменения исходного объекта.
    Счётчик proposed хранит только намерения; для факта нужен отчёт среды.
    """
    decision = command(state, percept)
    return State(state.next_tick + 1,
                 state.proposed + int(decision is Command.PROCESS),
                 state.stopped or decision is Command.STOP)


def step(state: State, percept: Percept) -> tuple[State, Command]:
    """Атомарный учебный такт: проверить порядок, вычислить оба выхода.
    Нельзя передать будущий или повторный такт вместо ожидаемого.
    """
    if percept.tick != state.next_tick:
        raise ValueError("unexpected tick")
    return remember(state, percept), command(state, percept)


def simulate_effect(decision: Command, available: bool) -> bool:
    """Синтетический исполнитель: даже PROCESS может не выполниться."""
    return decision is Command.PROCESS and available


if __name__ == "__main__":
    s = State()
    for p, available in [(Percept(0, "job-1", True), False),
                         (Percept(1, "job-2", False), True),
                         (Percept(2, "job-3", True), True)]:
        s, c = step(s, p)
        print(p.tick, c.value, "effect=", simulate_effect(c, available), "state=", s)

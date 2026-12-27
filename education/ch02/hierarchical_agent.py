"""CMP-EDU-22 — Учебное иерархическое управление, версия 0.1.
Источник идеи: Poole & Mackworth, 3e, §2.2:
https://artint.info/3e/html/ArtInt3e.Ch2.S2.html
Паспорт: DOCS/education/CH02_DESIGN.md, CMP-EDU-22.
Вход: план из идентификаторов, наблюдение среды, лимит попыток задачи.
Выход: актуальный план, статус и отчёт нижнего уровня.
Слои: верхний ведёт план; средний решает задачу; нижний проверяет допуск
и имитирует действие. Нижняя политика независима от решения верхнего слоя.
Не выполнять I/O, реальные команды или бесконечные циклы.
"""
from dataclasses import dataclass
from enum import Enum
from core_controller import Command, Percept, State, step, simulate_effect


class Status(str, Enum):
    READY = "READY"
    RETRY = "RETRY"
    DONE = "DONE"
    FAILED = "FAILED"
    STOPPED = "STOPPED"


@dataclass(frozen=True)
class Plan:
    remaining: tuple[str, ...]
    attempts: int = 0
    status: Status = Status.READY

    def __post_init__(self):
        if (not isinstance(self.remaining, tuple)
                or any(not isinstance(j, str) or not j.strip() for j in self.remaining)
                or type(self.attempts) is not int or self.attempts < 0
                or not isinstance(self.status, Status)):
            raise ValueError("invalid plan")


@dataclass(frozen=True)
class Feedback:
    job_id: str | None
    command: Command
    executed: bool
    status: Status


def tick(plan: Plan, core: State, allowed: bool, available: bool,
         max_attempts: int = 2, stop: bool = False) -> tuple[Plan, State, Feedback]:
    """Один ограниченный такт. Верхний план не считается выполненным
    без положительного подтверждения исполнителя. Отказ не скрывается.
    """
    if type(max_attempts) is not int or max_attempts < 1:
        raise ValueError("invalid limit")
    if type(available) is not bool:
        raise ValueError("invalid availability")
    if plan.status in (Status.DONE, Status.FAILED, Status.STOPPED):
        return plan, core, Feedback(None, Command.STOP, False, plan.status)
    if stop or core.stopped:
        core, c = step(core, Percept(core.next_tick, None, False, True))
        return Plan(plan.remaining, plan.attempts, Status.STOPPED), core, Feedback(None, c, False, Status.STOPPED)
    if not plan.remaining:
        return Plan((), 0, Status.DONE), core, Feedback(None, Command.WAIT, False, Status.DONE)
    if plan.attempts >= max_attempts:
        return Plan(plan.remaining, plan.attempts, Status.FAILED), core, Feedback(plan.remaining[0], Command.STOP, False, Status.FAILED)

    # Верхний уровень выдаёт задачу; нижний проверяет вход и политику.
    job = plan.remaining[0]
    core, c = step(core, Percept(core.next_tick, job, allowed))
    done = simulate_effect(c, available)
    # Отчёт идёт вверх; только подтверждённое исполнение сокращает очередь.
    if done:
        remaining = plan.remaining[1:]
        nxt = Plan(remaining, 0, Status.READY if remaining else Status.DONE)
    elif c is Command.DENY or plan.attempts + 1 >= max_attempts:
        nxt = Plan(plan.remaining, plan.attempts + 1, Status.FAILED)
    else:
        nxt = Plan(plan.remaining, plan.attempts + 1, Status.RETRY)
    return nxt, core, Feedback(job, c, done, nxt.status)


if __name__ == "__main__":
    p, s = Plan(("job-1", "job-2")), State()
    for availability in (False, True, True):
        p, s, report = tick(p, s, True, availability)
        print(report, p)

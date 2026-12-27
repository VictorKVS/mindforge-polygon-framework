"""CMP-EDU-T — Проверка учебных контрактов; см. CH02_DESIGN.md.
Тесты независимы от печати демонстраций; фиксированные входы/ожидаемые выходы.
Проверяют только образовательную модель, не квалификацию защищённого агента.
"""
import unittest
from core_controller import State, Percept, Command, step, simulate_effect
from hierarchical_agent import Plan, Status, tick
from policy_experiment import Case, compare


class TestController(unittest.TestCase):
    def test_T21_01_allowed_intent_not_execution(self):
        s, c = step(State(), Percept(0, "x", True))
        self.assertEqual((s.proposed, c), (1, Command.PROCESS))
        self.assertFalse(simulate_effect(c, False))
        self.assertTrue(simulate_effect(c, True))

    def test_T21_02_denied(self):
        s, c = step(State(), Percept(0, "x", False))
        self.assertEqual((s.proposed, c), (0, Command.DENY))

    def test_T21_03_stop_latches(self):
        s, c = step(State(), Percept(0, None, False, True))
        s, c = step(s, Percept(1, "x", True))
        self.assertEqual(c, Command.STOP)

    def test_T21_04_future_tick(self):
        with self.assertRaises(ValueError):
            step(State(), Percept(1, "x", True))

    def test_T21_05_invalid_input(self):
        with self.assertRaises(ValueError):
            Percept(0, "x", "true")

    def test_T21_06_idle(self):
        s, c = step(State(), Percept(0, None, True))
        self.assertEqual((s.next_tick, c), (1, Command.WAIT))


class TestHierarchy(unittest.TestCase):
    def test_T22_01_feedback_and_order(self):
        p, s, r = tick(Plan(("x", "y")), State(), True, False)
        self.assertEqual((p.remaining, p.status, r.executed), (("x", "y"), Status.RETRY, False))
        p, s, r = tick(p, s, True, True)
        self.assertEqual(p.remaining, ("y",))
        p, s, r = tick(p, s, True, True)
        self.assertEqual(p.status, Status.DONE)

    def test_T22_02_timeout(self):
        p, s, r = tick(Plan(("x",)), State(), True, False, 1)
        self.assertEqual((p.status, p.remaining), (Status.FAILED, ("x",)))
        self.assertEqual(tick(p, s, True, True)[0], p)

    def test_T22_03_denied(self):
        p, s, r = tick(Plan(("x",)), State(), False, True)
        self.assertEqual((p.status, r.executed), (Status.FAILED, False))

    def test_T22_04_stop(self):
        p, s, r = tick(Plan(("x",)), State(), True, True, stop=True)
        self.assertEqual((p.status, r.command), (Status.STOPPED, Command.STOP))

    def test_T22_05_empty(self):
        self.assertEqual(tick(Plan(()), State(), True, True)[0].status, Status.DONE)

    def test_T22_06_invalid_limit(self):
        with self.assertRaises(ValueError):
            tick(Plan(("x",)), State(), True, True, 0)


class TestAB(unittest.TestCase):
    def test_T23_01_same_success_fewer_attempts(self):
        r = compare((Case(True, False), Case(True, False), Case(True, True)))
        self.assertEqual(r["A"]["accepted"], r["B"]["accepted"])
        self.assertLess(r["B"]["proposals"], r["A"]["proposals"])

    def test_T23_02_regression(self):
        r = compare((Case(True, False), Case(True, True), Case(False, True)))
        self.assertLess(r["B"]["quality"], r["A"]["quality"])
        self.assertEqual(r["A"]["denied"], r["B"]["denied"])

    def test_T23_03_empty(self):
        self.assertIsNone(compare(())["delta_quality"])


if __name__ == "__main__":
    unittest.main()

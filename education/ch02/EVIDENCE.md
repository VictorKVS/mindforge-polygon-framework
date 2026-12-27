# CH02 — первичная проверка
Дата 27.12.2026; Python 3.12.16, Linux, временная рабочая папка; Python 3.10/Windows ещё не проверены. Команды: python -m unittest -v; python core_controller.py; python hierarchical_agent.py; python policy_experiment.py. Все завершились с кодом 0. 15/15 тестов, три демонстрации. Сфера EDUCATIONAL / NOT QUALIFIED.
 
```text
test_T23_01_same_success_fewer_attempts (test_ch02.TestAB.test_T23_01_same_success_fewer_attempts) ... ok
test_T23_02_regression (test_ch02.TestAB.test_T23_02_regression) ... ok
test_T23_03_empty (test_ch02.TestAB.test_T23_03_empty) ... ok
test_T21_01_allowed_intent_not_execution (test_ch02.TestController.test_T21_01_allowed_intent_not_execution) ... ok
test_T21_02_denied (test_ch02.TestController.test_T21_02_denied) ... ok
test_T21_03_stop_latches (test_ch02.TestController.test_T21_03_stop_latches) ... ok
test_T21_04_future_tick (test_ch02.TestController.test_T21_04_future_tick) ... ok
test_T21_05_invalid_input (test_ch02.TestController.test_T21_05_invalid_input) ... ok
test_T21_06_idle (test_ch02.TestController.test_T21_06_idle) ... ok
test_T22_01_feedback_and_order (test_ch02.TestHierarchy.test_T22_01_feedback_and_order) ... ok
test_T22_02_timeout (test_ch02.TestHierarchy.test_T22_02_timeout) ... ok
test_T22_03_denied (test_ch02.TestHierarchy.test_T22_03_denied) ... ok
test_T22_04_stop (test_ch02.TestHierarchy.test_T22_04_stop) ... ok
test_T22_05_empty (test_ch02.TestHierarchy.test_T22_05_empty) ... ok
test_T22_06_invalid_limit (test_ch02.TestHierarchy.test_T22_06_invalid_limit) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.003s

OK
0 PROCESS effect= False state= State(next_tick=1, proposed=1, stopped=False)
1 DENY effect= False state= State(next_tick=2, proposed=1, stopped=False)
2 PROCESS effect= True state= State(next_tick=3, proposed=2, stopped=False)
Feedback(job_id='job-1', command=<Command.PROCESS: 'PROCESS'>, executed=False, status=<Status.RETRY: 'RETRY'>) Plan(remaining=('job-1', 'job-2'), attempts=1, status=<Status.RETRY: 'RETRY'>)
Feedback(job_id='job-1', command=<Command.PROCESS: 'PROCESS'>, executed=True, status=<Status.READY: 'READY'>) Plan(remaining=('job-2',), attempts=0, status=<Status.READY: 'READY'>)
Feedback(job_id='job-2', command=<Command.PROCESS: 'PROCESS'>, executed=True, status=<Status.DONE: 'DONE'>) Plan(remaining=(), attempts=0, status=<Status.DONE: 'DONE'>)
{
  "persistent_failure": {
    "A": {
      "planned": 3,
      "accepted": 1,
      "proposals": 3,
      "denied": 0,
      "waited": 0,
      "quality": 0.3333333333333333
    },
    "B": {
      "planned": 3,
      "accepted": 1,
      "proposals": 2,
      "denied": 0,
      "waited": 1,
      "quality": 0.3333333333333333
    },
    "delta_quality": 0.0,
    "scope": "SYNTHETIC_ILLUSTRATION_NOT_QUALIFICATION"
  },
  "transient_failure": {
    "A": {
      "planned": 3,
      "accepted": 1,
      "proposals": 2,
      "denied": 1,
      "waited": 0,
      "quality": 0.3333333333333333
    },
    "B": {
      "planned": 3,
      "accepted": 0,
      "proposals": 1,
      "denied": 1,
      "waited": 1,
      "quality": 0.0
    },
    "delta_quality": -0.3333333333333333,
    "scope": "SYNTHETIC_ILLUSTRATION_NOT_QUALIFICATION"
  }
}

```

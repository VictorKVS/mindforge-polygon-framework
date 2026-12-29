# FTR-POL-DEVSECOPS-001 — Инженерный контур сборки, развертывания и эксплуатации
29.12.2026 | v0.1 | DOC_DRAFT / PROPOSED | ADR-POL-002 (предложение)
Основание: [FTR-POL-ARCH-001](FTR_POL_ARCH_001_SECURE_MODULAR_PLATFORM.md); базовая ревизия 3ca67e8bc245e55eba8637a355ebe3b7e3c142c3.
Назначение: постоянный контур SDLC/DevSecOps для POLYGON и подключаемых SUT. Не зависит от класса агента; класс — один вход решения об инфраструктуре, но не критерий сам по себе.

## 1. Логические компоненты
| ID | Компонент | Обязанность |
|---|---|---|
| ENG-01 | Source/Change Manager | Git, review, ADR, RTM, журнал изменений |
| ENG-02 | Build Manager | Зафиксированные входы, изолированная сборка, журнал, результаты |
| ENG-03 | Artifact Registry | Версии, OCI digest, SBOM, provenance, подпись, карантин/допуск, rollback |
| ENG-04 | Runtime Manager | Унифицированные адаптеры local/Compose/K8s/VM/remote |
| ENG-05 | Container Manager | Реестр, lifecycle, health, лимиты, сети, очистка |
| ENG-06 | DevSecOps Gate | SAST/SCA/secrets/IaC/образ/лицензии, политика допуска, независимое одобрение |
| ENG-07 | Observability | Метрики, traces, logs, алерты, correlation run_id |
| ENG-08 | Release & Recovery | Развертывание по digest, rollback, backup/restore, smoke |
| ENG-09 | Evidence & Diaries | Независимые доказательства, дневники архитектора/разработчика, протоколы |
| ENG-10 | Environment Registry | Профили, версии runtime, узлы, ресурсы, контроль мощности, стоимость |
Все компоненты логические; G1 может использовать модульный control plane и изолированные runner, без обязательных десяти микросервисов.

```mermaid
flowchart TD
  A[Требования / ADR / RTM] --> B[Git review]
  B --> C[Изолированная сборка]
  C --> D[SBOM + provenance + digest]
  D --> E{DevSecOps gate}
  E -->|отказ| F[Карантин и дефекты]
  E -->|допуск| G[Реестр артефактов]
  G --> H{Admission и профиль runtime}
  H --> I[Local / Compose / K8s / VM]
  I --> J[Независимые испытания POLYGON]
  J --> K[Evidence и release decision]
  I --> L[Телеметрия и остановка]
  K --> M[Развертывание или rollback]
```
Trust Plane проверяет разрешения отдельно от SUT, в том числе на каждом переходе. Не доверять сборочному артефакту только на основании его тегов или заявления об успешной сборке.

## 2. Контроль сборки и цепочки поставки
- Git SHA, clean/dirty status, lockfiles, digest базового образа, версию toolchain/runner, параметры, входы и платформу сборки фиксировать. Секреты не помещать в исходники, build args, слои и публичное evidence.
- BuildKit/OCI для контейнеров; wheel или другой пакет для простых локальных объектов. Изолированные сборщики; не передавать Docker socket или высокопривилегированные credentials непроверенному коду.
- Сформировать SBOM и provenance, хеши, результат проверки; при выпуске подписывать образ/manifest и проверять подпись, привязку provenance к digest и доверенному исполнителю. BuildKit предоставляет SBOM/provenance, но это само по себе не подтверждает воспроизводимость или сертификацию SLSA.
- Воспроизводимость: повторить независимую сборку по закрепленному manifest; сравнить digest при заявленной побитовой воспроизводимости, иначе описать отличия и повторить функциональные тесты; не считать неприменимую метрику PASS.
- Кандидаты инструментов: GitHub Actions или локальный runner; BuildKit/Buildx, pytest, Ruff, Semgrep, Gitleaks, Trivy, CycloneDX или SPDX, Syft/Cosign по необходимости. Выбор версий/лицензий и независимый тест каждого средства — отдельный ADR. Для CI минимальные token permissions; lockfile зависимостей workflow либо проверенные полные SHA; PR от недоверенного контрибьютора запускается без защищенных секретов.
- Этапы pipeline: validate manifest → unit/contract → scan code/deps/secrets → build → scan image/IaC → SBOM/provenance → quarantine/admission → controlled integration/security/AB → evidence/review → promote immutable digest. Отсутствие результата обязательной проверки — не PASS. Исключения только формально обоснованные, ограниченные по времени и с владельцем риска. Подпись не означает безопасность.

## 3. Container Manager
Управление через ограниченный интерфейс trusted runtime manager (не из SUT). Управляющий сокет Docker/cluster API не монтировать в SUT. Обязательные функции: inventory, pull/verify, configure, start, readiness/liveness, inspect, stop/cancel, cleanup, rollback, telemetry. Реестр: object/build/run ID, image digest, runtime profile, container/pod ID, resources, state, policy decision, timestamps, termination reason. Отслеживать CPU/RAM, GPU/VRAM где применимо, I/O, network, exit code, OOM, restarts, uptime, readiness. Политика: минимальные привилегии, непривилегированный пользователь где возможно, запрет privileged и лишних capabilities, read-only rootfs при совместимости, ограниченные тома/сеть/egress, отдельные secrets, лимиты времени/ресурсов, очистка только собственных ресурсов после сохранения evidence. Недоверенный код повышенного риска — усиленная изоляция VM или выделенный стенд; контейнер не абсолютная граница безопасности.
Предварительные кандидаты для эксплуатации: OpenTelemetry Collector, Prometheus/Grafana, сборщик логов; метрики контейнеров через выбранный exporter; инвентаризация/health через API runtime. Не включать dashboard с правами управления в сеть SUT.

## 4. Runtime Decision Matrix
| Профиль | Условия применения | Ограничения |
|---|---|---|
| RT-LOCAL | Доверенная низкорисковая функция, быстрый unit-test, один процесс | Не исполнять недоверенный код на хосте |
| RT-OCI | Один объект, требуется упаковка и контролируемая изоляция | Нет распределенного управления; ограничения ресурсов |
| RT-COMPOSE | Несколько локальных сервисов, один узел, воспроизводимый integration/AB | Не обещает HA между узлами |
| RT-K8S | Многоузловое размещение, масштабирование, планирование, rollout/rollback, требование HA | Нужны эксплуатационные ресурсы, RBAC, admission, сетевые политики, резервирование |
| RT-VM | Усиленная изоляция недоверенного SUT либо специальная среда | Выше накладные расходы; контроль образов и сети |
| RT-REMOTE | Внешний разрешенный стенд/сторонняя модель/сервис | Контракт и версионирование, контроль egress и данных |
Профили могут комбинироваться: Kubernetes может работать в VM; VM не заменяет DevSecOps. Kubernetes не обязан быть runtime каждого агента, не является сборщиком приложений и сам по себе не означает HA или безопасность.

| Класс | Типичный вариант (не ограничение) | Причина пересмотра |
|---|---|---|
| A0 | Local/OCI | большое число заданий, недоверенный код, HA |
| A1 | OCI/Compose | внешние сервисы, многопользовательский режим |
| A2 | Compose | многопользовательская нагрузка, независимые сервисы |
| A3 | Compose/K8s | длительные задачи, очереди, распределенная координация |
| A4 | Compose/K8s | масштабирование независимой проверки, SLA |
| A5 | Compose или K8s/VM | отдельный training runtime, ресурсы, изоляция |
| A6 | Compose или K8s/VM | параллельные эксперименты, HPC/GPU, исследовательская изоляция |
Малый A6 может работать локально, массовый A0 — в K8s. Выбор определяют контракт возможностей, доверие к SUT, данные, SLA/RTO/RPO, concurrency, число узлов, GPU, масштабирование, измеряемые издержки и эксплуатационная компетенция. Метрики и пороги задаются требованиями; не выдумывать численные пороги заранее.

Решение ADR-POL-002: сначала отфильтровать профили, которые НЕ удовлетворяют безопасности, функциональности, SLA, локализации данных и ресурсам; затем минимизировать стоимость принятого результата и сложность сопровождения среди допустимых. Сравнить TCO и пилотные измерения до выбора K8s. Никаких закупок для начального проектирования; локальная инфраструктура в экономном режиме. Целевая архитектура содержит интерфейс K8s с самого начала, реализация адаптера по критериям необходимости.

## 5. Контракты инженерного контура
C-BUILD: вход source_sha, toolchain, lockfile, build_profile, artifact; выход digest, provenance, SBOM, scan, status, run_id.
C-REG: register/query/promote/revoke; обязательна привязка digest + policy + approval, неизменяемый артефакт.
C-DEPLOY: plan/apply/status/stop/rollback/cleanup; профиль runtime, ресурсные ограничения, authorization context, immutable artifact, run_id; повтор/идемпотентность, timeout и ошибки.
C-HEALTH: readiness/liveness/state/observations; различить техническую готовность от качества агента.
C-GATE: subject/action/resource/context, allow/deny, policy version, reason, audit; fail-closed для защищенных действий.
C-EVID: trace, evidence hash, source, status, policy/evaluator version, retention. Не раскрывать секреты в выгрузке.
Контракты пока концептуальны; OpenAPI/JSON Schema, state machines и негативные сценарии — следующий этап.

## 6. Предварительная RTM и проверки
| REQ | Критерий | TEST |
|---|---|---|
| POL-ENG-001 | Зафиксированные входы/выходы сборки | T-ENG-001 replay manifest |
| POL-ENG-002 | Блокировка неподписанного/недопущенного release по принятой политике | T-ENG-002 admission negative |
| POL-ENG-003 | Недоверенный SUT не управляет runtime | T-ENG-003 unauthorized runtime access |
| POL-ENG-004 | Ограничение ресурса/остановка и сохранение evidence | T-ENG-004 quota/cancel |
| POL-ENG-005 | Замена совместимого runtime через контракт | T-ENG-005 profile compatibility |
| POL-ENG-006 | Развертывание по digest и возврат к допущенному артефакту | T-ENG-006 rollback |
| POL-ENG-007 | В журнале отсутствуют секреты, запись независима | T-ENG-007 redaction/ACL |
| POL-ENG-008 | Выбор инфраструктуры по измеренным требованиям, не классу | T-ENG-008 decision matrix |
| POL-ENG-009 | День архитектора и разработчика трассируется к ADR/commit/evidence | T-ENG-009 diary coverage |
| POL-ENG-010 | Выстроены сквозные наблюдения сборки и запуска | T-ENG-010 trace correlation |
Плановые тесты NOT_RUN. Связи с FTR-POL-ARCH-001, POL-REQ-001–010 предварительные; уточнить формальную RTM. Не заявлять SLSA-уровень, соответствие КИИ или ГИС без отдельной проверки.

## 7. Источники
Проверено 29.12.2026: [Docker Compose](https://docs.docker.com/compose/), [Docker Build attestations](https://docs.docker.com/build/metadata/attestations/), [Kubernetes Overview](https://kubernetes.io/docs/concepts/overview/), [GitHub Actions Secure use](https://docs.github.com/en/actions/reference/security/secure-use), [SLSA v1.2 Build Track](https://slsa.dev/spec/v1.2/build-track-basics), [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final). Ориентиры, не декларация соответствия. Внутренние: docs/engineering/COMMIT_STANDARD.md, docs/economics/FATHER_ECONOMIC_ENGINEERING_STANDARD.md, docs/economics/mathematics/FORMULA_REGISTER_AND_RTM.md. 
Следующий шаг G0: C4 L1/L2 с ENG-01–10, модель угроз, схемы потоков и паспорта контрактов; G1: вертикальный сквозной защищенный runner/registry/observability и минимальные проверяемые CI gates.

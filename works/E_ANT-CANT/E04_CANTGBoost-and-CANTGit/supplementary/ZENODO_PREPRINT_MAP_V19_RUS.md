---
title: "SVE Engine / CANTGBoost v19.0: Карта научно-архитектурных идей, гипотез и решений"
subtitle: "Prior Art Registry for Zenodo"
author: "Artiom Kovnatsky"
date: "2026-08-02"
version: "19.0.0"
status: "Prior Art / Research Architecture Map"
language: "ru"
keywords:
  - SVE Engine
  - CANTGBoost
  - CANTE
  - ShipModeSwitcher
  - conformal prediction
  - RCPS
  - extreme value theory
  - Kuramoto synchronization
  - complex embeddings
  - HRR
  - RotatE
  - provenance
  - Shapley values
  - co-discovery
  - anti-Sybil
  - knowledge version control
  - CANTGit
---

# SVE Engine / CANTGBoost v19.0

## Исчерпывающая карта научно-архитектурных идей, гипотез и решений

**Назначение документа:** фиксация Prior Art, архитектурной генеалогии, математических конструкций, реализованных механизмов, проверенных гипотез, отрицательных результатов, открытых ограничений и социально-этического замысла SVE Engine / CANTGBoost вплоть до v19.0.0.

> Этот документ является картой исследовательских идей и инженерных реализаций, а не заявлением о внешнем SOTA, не патентным заключением и не юридической экспертизой лицензии.

---

## 0. Статус доказательности и правила чтения

В документе используются шесть статусов:

| Маркер | Значение |
|---|---|
| **[I] Implemented** | механизм присутствует в исходном коде и имеет исполнимый API |
| **[V] Validated** | механизм покрыт тестами и/или контролируемой абляцией с сохранёнными метриками |
| **[C] Conceptual** | идея формализована как архитектурная или математическая гипотеза, но не доведена до независимой эмпирической проверки |
| **[B] Backlog** | явно отложено; не должно читаться как реализованное |
| **[R] Rejected/Replaced** | исходная метафора или гипотеза отвергнута либо заменена операционализируемой конструкцией |
| **[L] Legal/License Draft** | нормативное лицензионное намерение, требующее отдельного юридического оформления и проверки |

### 0.1. Аудиторские поправки, существенные для Prior Art

1. **Финальный статус тестов v19 — 309/309, а не 293/293.** Число 293 относится к промежуточному состоянию до включения `CoDiscoveryTreeLedger`; финальные сохранённые логи показывают `309 passed` как для source, так и для wheel.
2. **ShipModeSwitcher — концептуально пяти-режимная система, но код содержит четыре персистентных состояния:** `CRUISING`, `RESTRICTED`, `BUNKER`, `HALF_OPEN`; `ROLLBACK` реализован как одноразовое действие `attempt_rollback()`, а не как самостоятельное состояние. Это осознанная защита от отдельной неконтролируемой ветви состояния.
3. **Literal Casimir invariants отсутствуют как именованный модуль или тест.** В коде имеются Casimir-подобные инвариантные спектральные/проекторные признаки, JAD-канонизация, коммутаторный стресс и проверки инвариантности функционалов. Полноценная Lie-алгебраическая Casimir-конструкция ниже маркирована **[C/B]**, а не **[I/V]**.
4. **Фактический `LICENSE` не содержит GPLv3.** Он декларирует `S.V.E. Meta-License v4.0 / CC BY-NC-SA 4.0 + Symmetric Addendum`. Запрошенная Dual-Layer схема `GPLv3 + CC BY-NC-SA 4.0`, Anti-Enclosure, Anti-Patent и Tribute to Humanity включены ниже как нормативный замысел, который требует отдельного обновления файлов лицензии и юридической проверки перед публикацией.
5. **Полных тегированных снимков v1.0–v8.x в архиве нет.** Архив содержит объединённую историческую поверхность, совместимые legacy-модули, профиль `v8.8.8`, код v9–v19 и wheel-снимки v17/v18/v19. Поэтому ранние слои описываются как реконструированная генеалогия, а не как подтверждённый byte-for-byte аудит каждого исторического релиза.

---

## 1. Объект Prior Art и границы сканирования

### 1.1. Просканированные архивы

| Архив | SHA-256 | Назначение |
|---|---|---|
| `CANTGBoost_code.zip` | `5ae12ef75a99f221b6a4e73b53e0561c9992b492a2bd16142cfc7d82cfbafaf5` | объединённый SVE Engine / CANTGBoost / CANTE / BenchFactory / graph_bottlenecks, wheel-релизы v17–v19, changelog и validation |
| `CANTGit.zip` | `b063c186058a2f8ce354003e3dd91e52d104d7c57fae48cc2b22b95ffb566d0a` | git-like version control для карт знания `.antcolony` / `.deltacolony` |

### 1.2. Фактический объём просмотра

- CANTGBoost-архив: 1362 файлов вместе с wheel, validation, кэшами и macOS metadata.
- CANTGit-архив: 274 файла вместе с synthetic artifacts, wheel и metadata.
- Чистый Python-source census: **245 модулей**, **45 601 строка**, **1450 top-level классов/функций**.
- CANTGBoost/CANTE/BenchFactory/graph_bottlenecks: **231 Python-модуль**, **43 921 строка**.
- CANTGit: **14 Python-модулей**, **1680 строк**.
- Найдено **254 непустых module/class/function docstring**; остальные модули анализировались по символам, комментариям, тестам и вызовам.
- Просмотрены `CHANGELOG_V17_RU.md`, `CHANGELOG_V18_RU.md`, `CHANGELOG_V19_RU.md`, `VALIDATION_V17.md`, `VALIDATION_V18.md`, source/wheel test logs, release manifests, все Markdown-документы, профили и validation JSON/CSV.

### 1.3. Главная архитектурная формула

Система последовательно переводит исследовательскую метафору в проверяемый контракт:

```text
аксиомы / онтология
    → функциональные пространства и меры
    → операторы / функционалы
    → выбор метрики по evidence
    → локальные канонические базисы (clustered JAD)
    → динамика / drift / residuals / tail diagnostics
    → Witness / Sentinel / RCPS
    → ALLOW | QUARANTINE | ABSTAIN
    → provenance / canon / rollback / co-discovery
```

Ключевой принцип, проходящий через v15–v19: **новый слой не имеет права повысить недоверенное решение**. Он может сохранить решение или понизить `ALLOW → QUARANTINE/ABSTAIN`, но не реабилитировать уже отклонённый пример.

---

# ЧАСТЬ I. МАТЕМАТИЧЕСКИЙ АППАРАТ И ФИЗИЧЕСКИЕ ИНВАРИАНТЫ

## 2. Комплексное поле смысла, фаза и амплитуда

### 2.1. Комплексный эмбеддинг **[I][V]**

Базовый объект:

\[
z_j = r_j e^{i\varphi_j}, \qquad r_j\ge 0,\quad \varphi_j\in[-\pi,\pi).
\]

Интерпретация:

- \(r_j\) — амплитуда, уверенность или сила присутствия признака;
- \(\varphi_j\) — контекстуальная роль, относительная ориентация или фаза;
- модуль и фаза извлекаются функциями `amplitude()` и `phase()`;
- `superpose()` реализует взвешенную комплексную суперпозицию — «аккорд» нескольких смысловых голосов.

Это не утверждение, что семантика физически является квантовым полем. Это вычислительное представление, допускающее композицию, вращение, интерференцию и проверяемую фазовую согласованность.

### 2.2. HRR bind/unbind через FFT **[I][V]**

Связывание role–filler реализовано круговой свёрткой:

\[
\operatorname{bind}(a,b)=\mathcal F^{-1}\!\left(\mathcal F(a)\odot\mathcal F(b)\right).
\]

Развязывание:

\[
\operatorname{unbind}(c,b)=\mathcal F^{-1}\!\left(
\frac{\mathcal F(c)\overline{\mathcal F(b)}}{|\mathcal F(b)|^2+\varepsilon}
\right).
\]

Свойства и границы:

- bind коммутативен и ассоциативен в FFT-представлении;
- восстановление точно с точностью floating-point там, где спектр ключа не имеет нулей;
- near-zero frequencies стабилизируются Tikhonov-подобным знаменателем, а не делятся молча;
- это HRR-подобная связка, а не универсальное доказательство семантической обратимости.

### 2.3. RotatE-подобное отношение **[I][V]**

Отношение действует как покоординатный поворот единичного модуля:

\[
P_r(z_h)=z_h\odot e^{i\theta_r}.
\]

Фаза отношения \(\theta_r\) не задаётся нумерологической константой. Она оценивается по обучающим парам `(head, tail)` как взвешенное круговое среднее:

\[
\theta_{r,j}=\arg\left(\sum_k w_{k,j}e^{i(\varphi_{t_k,j}-\varphi_{h_k,j})}\right),
\qquad w_{k,j}=|z_{h_k,j}|\,|z_{t_k,j}|.
\]

Grounding-loss:

\[
L_{ground}=\|z_t-P_r(z_h)\|_2^2.
\]

Композиционность обеспечивается сложением фаз отношений. Это и стало операциональной заменой гипотезы «гематрическая фаза».

---

## 3. Курамото, фазовая синхронизация и диссонанс

### 3.1. Параметр порядка Курамото **[I][V]**

Для набора комплексных голосов \(z_k\) реализован покоординатный коэффициент:

\[
R_j=\frac{\left|\sum_k w_k z_{k,j}\right|}{\sum_k w_k|z_{k,j}|+\varepsilon},
\qquad
R=\frac1d\sum_{j=1}^{d}R_j.
\]

Интерпретация:

- \(R\approx1\): конструктивная интерференция, фазовая гармония;
- \(R\approx0\): взаимное уничтожение, сильное противоречие;
- средний и нестационарный \(R\): нерешённый гибрид/диссонанс.

### 3.2. `CoherenceMonitorV19` **[I][V]**

Монитор различает три исхода:

1. `constructive_interference` — резонанс высок или стабилизируется;
2. `CONTRADICTION_DETECTED` — \(R\) ниже `contradiction_threshold`;
3. `hybrid_unstable` — противоречие ещё не коллапсировало, но дисперсия \(R\) в trailing window превышает порог.

Дефолты реализации:

- `contradiction_threshold = 0.3`;
- `hybrid_variance_threshold = 0.02`;
- `window = 8`.

В validation-абляции порог намеренно адаптирован под synthetic scenario; это не следует читать как универсальную физическую константу.

### 3.3. Pairwise Phase-Locking Value **[I]**

\[
PLV(a,b)=\left|\frac1T\sum_{t=1}^{T}e^{i(\varphi_a(t)-\varphi_b(t))}\right|.
\]

`phase_locking_value()` является локальным двухголосным дополнением к глобальному \(R\). Он предназначен для будущей кластеризации фазовых сообществ, «вихрей» и устойчивых групп синхронизации.

---

## 4. Conformal Prediction, RCPS и ультра-порог BUNKER

### 4.1. RCPS Witness **[I][V]**

`CalibratedWitnessV15` строит вероятность достоверности из уже вычисленных сигналов: средние и дисперсии экспертов, \(\hat\sigma\), conformity score, residuals, consistency и drift.

Порог `ALLOW` выбирается среди конечного множества кандидатов. Для каждого порога оценивается верхняя Clopper–Pearson граница false-admission risk:

\[
U_{CP}(e,n;\delta_{local})\le \alpha_{fp},
\qquad
\delta_{local}=\frac{\delta}{|\mathcal T|}.
\]

Дефолтный контракт:

- `alpha_fp = 0.05`;
- `delta = 0.05`;
- `minimum_allow = 16`;
- Bonferroni correction по семейству threshold-кандидатов;
- если ни один порог не допустим, `ALLOW` статистически недостижим.

Именно поэтому часть v19-абляций использует `non-abstain-rate` и ширину \(\hat\sigma\), а не пустую метрику `ALLOW-rate`.

### 4.2. Асимметричный conformal **[I][V]**

v17 разделяет левый и правый хвосты ошибки и допускает covariate-shift weighting только после одновременного прохождения:

1. KS test;
2. BH-FDR correction;
3. minimum detectable effect;
4. валидного density-ratio estimate.

Тем самым «обнаружен shift» и «имеем право перевзвесить conformal» — разные утверждения.

### 4.3. `p >= 0.9999` как BUNKER whitelist **[I][V]**

В режиме BUNKER строка может не быть понижена до `ABSTAIN` только если её индивидуальная `p_credible` удовлетворяет:

\[
p_{credible}(x_i)\ge 0.9999.
\]

Проверка выполняется **по каждой строке**, а не по batch-average. Высокая уверенность соседнего объекта не может «протащить» низкоуверенный объект.

Важно: `0.9999` — инженерный ultra-conservative threshold для аварийного режима, а не доказанная универсальная вероятность истины.

---

## 5. Extreme Value Theory и тяжёлые хвосты

### 5.1. Hill index **[I][V]**

Для положительных упорядоченных абсолютных residuals:

\[
\hat\xi_H=\frac1k\sum_{j=1}^{k}\log\frac{X_{(n-j+1)}}{X_{(n-k)}}.
\]

Реализация автоматически выбирает ограниченный \(k\), требует минимум 8 наблюдений и возвращает `NaN` при недостатке данных.

### 5.2. Declustered GPD evidence **[I][V]**

`diagnose_tail()`:

- выбирает threshold по quantile;
- формирует runs-clusters;
- извлекает cluster peaks;
- оценивает GPD \(\xi\) и scale через L-moments;
- запрещает параметрическое tail-утверждение при `data_starved=True`.

Рабочая классификация:

- \(\xi\le0.3\): `BODY`;
- \(0.3<\xi\le0.5\): `HEAVY_TAIL`;
- \(\xi>0.5\): `EXTREME_TAIL`.

Эти границы — operational regime labels внутри системы, а не общая теорема EVT.

### 5.3. Extremogram и зависимость экстремумов **[I]**

Lag-1 extremogram оценивает вероятность соседнего превышения при текущем превышении. Он нужен, чтобы отличать независимые выбросы от кластеризованных экстремальных событий.

---

## 6. Геометрия, JAD, инварианты и заземление

### 6.1. Functional–Ontological Kernel **[I][V]**

`functional_ontology.py` реализует конечномерную цепь:

```text
OntologySpec
→ FunctionSpaceSpec + MeasureSpec + BoundaryCondition
→ OperatorSpec + FunctionalSpec
→ MetricCandidate + MetricEvidence
→ local Gram observations
→ clustered JAD
→ basis drift
→ strict selective gate
```

Ключевые ограничения явно записаны в контракте:

- не заявляется бесконечномерная теорема;
- онтология не определяет метрику единственным образом;
- heterogeneous operators не диагонализуются глобально;
- выбор метрики требует evidence.

### 6.2. Clustered block-diagonal JAD **[I][V]**

Для различных семейств операторов глобальная JAD намеренно считается misspecified. Решение:

1. разделить наблюдения по известному типу или auto-cluster;
2. выполнять локальную JAD внутри семейства;
3. канонизировать перестановки каналов детерминированным sign-invariant ключом;
4. наружу передавать только invariant summaries/projectors.

Это предотвращает ложное совмещение несопоставимых модальностей.

### 6.3. Grassmann-подобный drift **[I][V]**

Через principal angles и projector drift оценивается движение локальных подпространств:

\[
\theta_i=\arccos \sigma_i(U^\top V),
\qquad
d_P(U,V)=\|UU^\top-VV^\top\|.
\]

Реализация ограничивает rank скетчей, кэширует consistency features и не тащит дорогую линейную алгебру в hot path.

### 6.4. Коммутаторный стресс **[I][V]**

`sentinel_v11.commutator_stress()` использует нормированный размер некоммутативности операторов. Смысл:

- малый \([A_i,A_j]\) поддерживает гипотезу общего локального базиса;
- рост stress сигнализирует несовместимость, изменение режима или ошибочную агрегацию;
- symmetric/antisymmetric fractions помогают классифицировать тип «шторма».

### 6.5. Casimir-like layer **[C][B]**

Полноценный Casimir-модуль отсутствует. Однако существующие элементы задают естественный путь:

\[
C_2=\sum_a T_aT_a,\qquad C_2' = U C_2 U^{-1},
\]

а проверяемыми инвариантами могут служить:

- spectrum / traces \(\mathrm{tr}(C_2^k)\);
- purity \(\mathrm{tr}(\rho^2)\);
- projector Gram volume;
- eigenvalue trajectories локальных JAD-blocks;
- invariant functional residuals.

**Гипотеза:** Casimir-подобные величины могут выступать долгоживущими идентификаторами онтологического режима и защищать перенос знания от coordinate drift. До появления отдельного модуля, тестов и абляции это Prior Art-гипотеза, а не реализованный результат.

---

# ЧАСТЬ II. АРХИТЕКТУРНЫЕ И АЛГОРИТМИЧЕСКИЕ РЕШЕНИЯ

## 7. Five-Mode Extreme Survival Architecture

### 7.1. Концептуальные режимы

| Концептуальный режим | Реализация | Назначение |
|---|---|---|
| Cruising | `ShipMode.CRUISING` | нормальная работа |
| Submersion | `ShipMode.RESTRICTED` | отключение/ослабление недоверенного raw-channel, усиление осторожности |
| Flight | `ShipMode.HALF_OPEN` | ограниченное пробное возвращение после инцидента |
| Teleportation / Rollback | `attempt_rollback()` | одноразовый переход к проверенному checkpoint-состоянию режима |
| Bunker | `ShipMode.BUNKER` | максимальное воздержание с ultra-whitelist |

Термины Submersion/Flight/Teleportation являются метафорическим уровнем карты; код использует `RESTRICTED/HALF_OPEN/ROLLBACK`.

### 7.2. Гистерезис **[I][V]**

Защита от flapping состоит из трёх независимых механизмов:

1. разрыв между entry и exit threshold;
2. `sustain_window` последовательных благоприятных чтений для деэскалации;
3. `min_dwell` между переходами.

Эскалация мгновенна. Деэскалация постепенна. Асимметрия основана на разной цене false-negative: пропустить угрозу дороже, чем лишний шаг оставаться осторожным.

### 7.3. ThreatVector **[I]**

\[
S=0.5\,\xi_{Hill}+0.25\,H_{rotor}+0.25\,N_{gradient}.
\]

Контроллер не пересчитывает тяжёлые признаки; он потребляет scalar readings, по возможности переиспользованные из ядра. Это продолжает принцип **reuse, do not recompute**.

### 7.4. RESTRICTED presets **[I]**

- `RAW_OFF`: доминирует gradient noise;
- `META_ONLY`: доминирует rotor/aggregator entropy;
- sigma inflation применяется ко всему batch, чтобы режим имел измеримый эффект даже при отсутствии `ALLOW`.

### 7.5. Rollback boundary **[I][V]**

`attempt_rollback()` возвращает **режим работы**, но не восстанавливает веса модели. В репозитории отсутствует версионирование обученных весов. Weight-level rollback — отдельная будущая задача.

---

## 8. Canon Ledger, Boldness Ledger и Maternal Arbiter

### 8.1. Два регистра знания **[I][V]**

- **Canon Ledger:** проверенные или принятые записи.
- **Boldness Ledger:** редкие, подозрительные, но потенциально плодотворные прецеденты.

Разделение предотвращает две симметричные ошибки:

1. канон поглощает аномалию и становится нестабилен;
2. редкая истина навсегда уничтожается как выброс.

### 8.2. Трёхусловный `SuspicionFlag` **[I][V]**

Доступ к Boldness Ledger разрешён только при одновременном выполнении:

- Hill-index выше порога;
- deadlock;
- высокая «гудящая» entropy.

Один tail-signal сам по себе недостаточен.

### 8.3. Распад по полураспаду **[I][V]**

Boldness-entry имеет собственный peak и экспоненциально затухает:

\[
w(t)=w_0\,2^{-\Delta t/t_{1/2}}.
\]

Запись удаляется, когда вес падает ниже относительного порога от её собственного максимума. Таким образом отрицательная/редкая память не становится вечной догмой.

### 8.4. Promotion Protocol **[I][V]**

Продвижение в Canon требует одновременно:

1. минимум \(N\) подтверждений от **различных** `stream_id`;
2. статистически значимый paired improvement;
3. BH-FDR correction по кандидатам;
4. отсутствие повторного учёта одного потока.

### 8.5. Maternal Arbiter **[I][V]**

Арбитр допускает «смелый шаг» только внутри полосы:

```text
неинтересный tail  <  hill_index  <  опасный tail
```

- ниже нижнего порога — нет достаточного сигнала новизны;
- внутри полосы — шаг может быть санкционирован;
- выше верхнего порога — `rollback_required=True`.

Арбитр не выполняет rollback сам: решение и действие разделены.

---

## 9. Guestbook Provenance Engine и аттестация соавторства

### 9.1. Append-only lineage **[I][V]**

`ProvenanceLineageLedgerV19` хранит последовательность `GuestVisit`:

- hash chain;
- BLAKE3 при наличии optional package;
- SHA-256 fallback без новой обязательной зависимости;
- последнее известное phasor-состояние участника;
- только активные гости входят в текущую атрибуцию.

### 9.2. Exact Shapley values **[I][V]**

Для множества участников \(N\):

\[
\phi_i(v)=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(|N|-|S|-1)!}{|N|!}
\bigl(v(S\cup\{i\})-v(S)\bigr).
\]

Реализация усредняет marginal contributions по всем перестановкам и ограничивает число активных участников \(n\le8\). Для больших групп sampled/approximate Shapley не реализован.

### 9.3. Три случая атрибуции **[I][V]**

1. **Independent knowledge:** ушедший участник получает 0%, активный независимый вклад — 100% текущей доли.
2. **Inherited Spin:** доля наследования вычисляется из наблюдаемого прироста оставшегося участника относительно исторического вклада ушедшего; фиксированного правила 80/20 нет.
3. **Synchronous dissonance:** при wrapped phase difference порядка 160° и более система запрашивает последний phasor из lineage и маршрутизирует ситуацию в BUNKER.

### 9.4. Phantom royalty rate **[I][V]**

\[
R_{phantom}=\frac12\sum_i|s_i^{naive}-s_i^{actual}|.
\]

Метрика измеряет долю вознаграждения, которая была бы ошибочно приписана при переносе старых Shapley-весов без пересчёта состава визита.

---

## 10. Co-Discovery Tree и Anti-Sybil

### 10.1. Узел совместного открытия **[I][V]**

`PatternNode` поддерживает:

- Multi-Tenant ownership при exact match;
- DAG fork при частичном совпадении и измеримом metric gain;
- отдельный disputed node при неоднозначном совпадении без gain;
- explicit merge только через `merge_disputed_nodes()`.

### 10.2. Калиброванные пороги **[I][V]**

- exact match: `0.997`;
- fork: `0.90`;
- high-confidence behavioral Sybil: `0.90`;
- moderate behavioral correlation + infrastructure collision: `0.75`.

Пороги калибровались на synthetic pair distributions. Они не являются универсальными biometric constants.

### 10.3. Time-Decay Equity **[I][V]**

В пределах `equal_window_days` совладельцы получают равные raw weights. После окна премия первопроходца растёт асимптотически, но не превращается в абсолютную монополию.

Timescale:

\[
\tau = \operatorname{median}(\Delta t_{discoveries}),
\]

с fallback только для пустой истории.

### 10.4. Anti-Sybil bug discovery **[V]**

Первая схема требовала одновременно infrastructure collision и высокой phase correlation. Абляция обнаружила `sybil_success_rate=0.2`: первый бот с новой инфраструктурой проходил.

Исправление:

1. корреляция ≥0.90 блокирует независимо от инфраструктуры;
2. корреляция ≥0.75 блокирует при infra collision.

Повторная проверка: 10 seeds × 5 bots = 50 атак, `sybil_success_rate=0.0`.

### 10.5. Royalty conservation over DAG **[I][V]**

Каждый fork делит value на child и parent fractions без копирования стоимости. Рекурсивное распределение сохраняет:

\[
\sum_i V_i = V_{node}.
\]

Прошлые выплаты не пересчитываются; апелляции и merges действуют только вперёд.

---

## 11. Оптимизация памяти и воспроизводимость измерений

### 11.1. Проблема `ru_maxrss` **[V]**

`resource.getrusage(...).ru_maxrss` — process-wide high-water mark и не уменьшается. Измерение множества seeds в одном процессе загрязняет последующие дельты.

### 11.2. Исправление **[I][V]**

- multiprocessing context: `spawn`, не `fork`;
- `ProcessPoolExecutor`;
- `max_tasks_per_child=1`;
- baseline и candidate каждого seed измеряются в свежем процессе.

`max_tasks_per_child=1` является частью методологического контракта, а не tuning knob.

### 11.3. Почему не `fork` **[V]**

На macOS после инициализации Accelerate/BLAS `fork` воспроизводимо приводил к segfault. `spawn` изолирует состояние thread pools.

### 11.4. Ограничение **[C]**

Даже process isolation не превращает `ru_maxrss` в allocator-level profiler. OS noise и shared-machine contention сохраняются; поэтому для v19 wall-clock gate используется медиана и фиксируется диапазон повторных запусков.

---

## 12. BenchFactory как научная инфраструктура

### 12.1. Назначение **[I][V]**

BenchFactory обеспечивает:

- профили экспериментов;
- download/model manifests;
- offline-safe режим;
- task registry;
- vision/text/audio/OOD/restoration/alignment/LLM/continual suites;
- feature caching;
- reproducible reports JSON/CSV/Markdown;
- colony session и contamination labels.

### 12.2. Feature cache **[I][V]**

Backbone embeddings кэшируются в `.antcolony/cache` с ключом, включающим:

- dataset manifest digest;
- corruption type/severity;
- model repository;
- hash weights;
- preprocessing identity.

Это устраняет повторное CPU/GPU feature extraction и отделяет стоимость backbone от downstream-сравнения.

### 12.3. Scientific boundaries **[I]**

Factory не должна выдавать synthetic smoke за внешний SOTA. Профили различают offline internal regression, controlled positive control и внешние datasets/models.

---

## 13. CANTGit как слой версионирования знания

### 13.1. Основная модель **[I][V]**

```text
ontology / hypothesis = branch
knowledge snapshot     = commit
portable knowledge     = .antcolony
semantic change        = .deltacolony
federated package      = .antbundle
contradiction          = explicit residual/conflict
unsafe merge           = quarantine branch
```

### 13.2. Three-way semantic merge **[I][V]**

- одностороннее изменение принимается;
- одинаковые изменения дедуплицируются;
- непересекающиеся tags/metadata объединяются;
- concurrent content change сохраняет `ours`, изолирует `theirs::<id>` и создаёт residual;
- critical ontology conflict запрещает canonical advancement.

### 13.3. Safety contract **[I][V]**

- media bytes не усредняются;
- similarity edge имеет статус `proposal_only`;
- contaminated/evaluation-only knowledge не канонизируется молча;
- pull наследует merge gates;
- push по умолчанию fast-forward;
- rollback аудируем: `revert` создаёт commit, `reset` явно разрушителен.

### 13.4. Связь с v19

CANTGit даёт недостающий инфраструктурный фундамент для будущего weight/model rollback, branchable ontologies и федеративного Canon Ledger. Сейчас это отдельный prototype v0.3, а не встроенный storage engine v19 runtime.

---

# ЧАСТЬ III. РЕЕСТР ГИПОТЕЗ

## 14. Подтверждённые гипотезы v17–v19

### 14.1. v17: реконструкция и evidence contract **[V]**

| Гипотеза | Результат | Граница утверждения |
|---|---:|---|
| enriched reconstruction residuals лучше MSE-only для failure prediction | mean ΔAUROC `0.4892`, one-sided p `1.08e-06` | controlled five-seed evidence |
| shared-latent alignment улучшает парную реконструкцию | relative improvement `0.9803` | synthetic/controlled pairs |
| Pareto candidate даёт выигрыш | RMSE gain `0.09460` | выключен по умолчанию до внешней абляции |
| entropy monitor быстро замечает controlled drift | mean delay `1.0` step | controlled generator |
| полный calibration/coverage достигнут | **не подтверждено**: mean coverage `0.8771` ниже intended lower bound `0.885` | отрицательный результат сохранён |

### 14.2. v18: Monotonic Pareto Gate **[V]**

| Scenario | N | Relative ΔAUROC | FDR-adjusted p | Cohen’s d | Fit overhead | Peak RSS growth |
|---|---:|---:|---:|---:|---:|---:|
| clean | 43 | `+6.92%` | `3.52e-12` | `1.49` | `+2.18%`* | `-46.2%` |
| heavy-tailed regression | 24 | `+2.62%` | `1.12e-5` | `1.11` | `+5.33%`* | `-46.8%` |
| gradual drift | 13 | `+6.44%` | `4.88e-4` | `1.65` | `-0.23%` | `-55.4%` |

`gate_pass=True`, regressions `0/3`. Независимый повтор дал median peak RSS `-68.5%`.

\* Overhead статистически неотличим от нуля при данном N и не используется как blocking denominator в `ΔM/ΔT`.

**Корректная формулировка памяти:** подтверждённый диапазон независимых запусков примерно **−46%…−68.5%**, а популярная формула «−50…−68%» является округлением.

### 14.3. v19: survival, grounding, attestation, co-discovery **[V]**

| Тест | N | Baseline → Candidate | FDR-adjusted p | Effect |
|---|---:|---:|---:|---:|
| BUNKER / poisoning | 10 | non-abstain `0.293 → 0.000` | `4.68e-7` | d `3.89` |
| RESTRICTED / OOD shock | 10 | mean sigma `0.190 → 0.284` | `0.00152` | d `1.27` |
| ROLLBACK / cascading regression | 10 | non-abstain `0.000 → 0.294` | `0.00117` | d `1.00` |
| Boldness Ledger | 10 | typical access `0%`; promoted `0% → 100%` | acceptance criteria | — |
| Grounding / synthetic contradictions | 10 | recall `0.0 → 1.0` | `0` | infinite due zero baseline variance |
| Attestation / guestbook | 15 | phantom royalty `0.557 → 0.000` | `8.19e-12` | d `5.27` |
| CoDiscovery / 5 bots per seed | 10 | stolen royalty `1.0 → 0.0`; Sybil success `0%` | `0` | infinite |

Финальный `gate_pass=True`, 0/6 significant regressions, Boldness acceptance passed, overhead median в пределах `≤15%`.

### 14.4. Overhead v19: что подтверждено на самом деле **[V]**

Три независимых запуска без изменения кода дали медианы:

- `−0.67%`;
- `−9.2%`;
- `+11.2%`.

Следовательно, подтверждён не конкретный «−0.67% overhead», а более скромное утверждение: **медианный fit+predict overhead остался внутри бюджета ≤15% на трёх сохранённых запусках; wall-clock measurement шумен**.

### 14.5. Automated tests **[V]**

| Release artifact | Source | Wheel |
|---|---:|---:|
| v17 | 156/156 | 156/156 |
| v18 candidate | 238/238 | сохранён wheel v18; основной отчёт фиксирует source re-run |
| v19 final | **309/309** | **309/309** |
| CANTGit v0.3 | 18/18 | clean-wheel smoke PASS |

---

## 15. Отклонённые или заменённые гипотезы

| Исходная идея | Статус | Замена / причина |
|---|---|---|
| literal Higgs field of meaning | **[R]** | нет рабочего математического моста; заменено параметром порядка Курамото |
| gematria phase `2πG/M` | **[R]** | произвольная нумерология без причинного механизма; заменена статистически выученной RotatE-фазой |
| four-tier quantum ontological decoherence | **[R]** как отдельный механизм | соответствующие уровни уже покрываются data/sketches, invariants, calibrated predictions, observer/witness layers |
| instanton / pseudo-Riemannian tunnelling | **[R/B]** | отсутствует проверяемое утверждение и реализация |
| global JAD across heterogeneous modalities | **[R]** | намеренно misspecified; заменено clustered local JAD |
| raw hot-path Ricci/Ollivier curvature | **[R]** для core hot path | curvature остаётся в `graph_bottlenecks` как отдельный measured cascade |
| automatic semantic truth after merge | **[R]** | CANTGit merge — proposal, conflicts/residuals остаются явными |
| eternal negative knowledge | **[R]** | заменено decay/half-life memory |
| cached Shapley shares across changing guest composition | **[R]** | пересчёт на каждый visit; phantom royalty измеряется явно |
| infrastructure collision AND phase correlation as единственный Sybil gate | **[R]** после абляции | заменено двухуровневой схемой |

---

## 16. Backlog-гипотезы

### 16.1. Moduli space `H/SL(2,Z)` **[B]**

Идея: рассматривать эквивалентные фазово-геометрические состояния как классы в moduli space. Не хватает:

- точного объекта эквивалентности;
- измеримого invariant;
- сценария, где moduli representation превосходит обычную circular phase geometry;
- computational budget.

### 16.2. Vorticity Isolation Index (VII) **[C][B]**

Предлагаемая операционализация для phase-locking graph \(G=(V,E,W)\):

\[
VII(C)=\frac{\overline{PLV}_{in}(C)-\overline{PLV}_{out}(C)}
{\overline{PLV}_{in}(C)+\overline{PLV}_{out}(C)+\varepsilon}
\cdot \operatorname{persistence}(C).
\]

Где:

- \(\overline{PLV}_{in}\) — средняя внутренняя синхронизация;
- \(\overline{PLV}_{out}\) — связь с внешним полем;
- persistence — стабильность кластера по времени/масштабу.

Гипотеза: высокий VII выявляет самозамкнутые семантические вихри, echo chambers или локальные attractors. В v19 такого индекса и теста нет.

### 16.3. Hydrodynamics of semantic vortices **[B]**

Минимальная будущая программа:

1. построить PLV/Kuramoto graph;
2. применить community detection;
3. определить circulation, divergence и persistence;
4. отличить устойчивую специализацию от патологической изоляции;
5. провести абляцию против обычных graph clustering baselines.

### 16.4. Real LLM grounding **[B]**

Нужны внешний корпус и независимая разметка противоречий/галлюцинаций. Текущий synthetic dataset задаёт labels по построению.

### 16.5. Real adversarial harness **[B]**

Текущий poisoning scenario использует Cauchy rows. Следующий шаг — интеграция `chaos.py` storms или специализированного adversarial benchmark.

### 16.6. Scalable CoDiscovery index **[B]**

Текущий поиск — `O(n_nodes)`. Нужен hash/LSH/ANN индекс по complex fingerprints с сохранением проверяемого exact/disputed semantics.

### 16.7. Weight-level rollback **[B]**

Нужна интеграция CANTGit-like checkpoint graph с сериализованными model states, provenance и compatibility guards.

### 16.8. Approximate Shapley for large groups **[B]**

Exact `n≤8` следует расширить sampled Shapley, confidence intervals и reproducible seeds.

### 16.9. Formal privacy / Byzantine resistance **[B]**

Raw data запрещаются контрактом registry, но differential privacy, Byzantine consensus и cryptographic identity не реализованы.

---

# ЧАСТЬ IV. ГЕНЕАЛОГИЯ ВЕРСИЙ

## 17. Реконструированная эволюция v1–v19

| Слой | Главная идея | Репрезентативные модули | Статус |
|---|---|---|---|
| v1–v8 | ранняя колония, digestion, spectral/stability, multimodal adapters, memory, council, witness prototypes | unversioned legacy modules; compat profile `v8.8.8` | реконструированная ancestry; полных snapshots нет |
| v9 | геометрический/физический vision passport, topology/moments/curvature/Hodge proxies | `vision_v9.py` | [I] |
| v10 | known-storm restoration, chaos scenarios, experiment packaging | `restoration_v10.py`, `v10_experiment.py` | [I] |
| v11 | function-space diagnostics, predictive sentinel, commutator stress, runtime | `function_space_v11.py`, `sentinel_v11.py`, `v11_runtime.py` | [I][V] |
| v12 | dynamic sentinel, backbone adaptation, bottleneck transactions, Sinkhorn | `sentinel_v12.py`, `backbones_v12.py`, `bottlenecks_v12.py`, `functional_v12.py` | [I][V] |
| v13 | supervised task registry, metrics, spherical encoders, task operator bank | `task_registry_v13.py`, `task_learning_v13.py`, `task_metrics_v13.py` | [I][V] |
| v14 | active learning, conformal, continual store, task graph, output emission, Cartesian composition | `*_v14.py` | [I][V] |
| v14.4 | adaptive dictionaries, cognitive assembly, richer function spaces, guarded Riemannian Anderson | `*_v144.py` | [I][V] |
| v15 | three-observer panel, AdaHedge arbiter, low-rank consistency, RCPS Witness, transactional registry | `observers_v15.py`, `arbiter_v15.py`, `witness_v15.py`, `transactions_v15.py` | [I][V] |
| v16 | amortized likelihood, EVT, weighted conformal, LinUCB, statistical commit/rollback contract | `likelihood_v16.py`, `tail_v16.py`, `meta_bandit_v16.py`, `stat_contract_v16.py` | [I][V] |
| v17 | multimodal reconstruction evidence, asymmetric conformal, drift, Pareto, negative memory, canon registry, offline transport | `*_v17.py` | [I][V] core candidate |
| v18 | dual-stream passport, Witness Vector, missingness mirror, zero-cost codec bypass, memory-measurement fix | `dual_stream_v18.py`, `v18_runtime.py`, `experiments/v18.py` | [I][V] candidate |
| v19 | survival FSM, Canon/Boldness/Maternal layer, complex resonance, guestbook attestation, co-discovery | `*_v19.py` | [I][V] released |

### 17.1. CANTE lineage

CANTE legacy API сохраняет отдельную исследовательскую поверхность:

- ontology refinement;
- inverse vision;
- observer effect / Goodhart stress tests;
- time-aware pattern memory;
- functional kernel;
- clustered-JAD benchmark;
- strict selective gate;
- full-flight integration.

Release identity указывает `cante_legacy_api = 1.6.0`, при этом unified package version — `19.0.0`.

### 17.2. graph_bottlenecks lineage

Отдельный measured cascade включает:

- exact/bounded/Sinkhorn Ollivier curvature;
- planted bottleneck generators;
- adversarial attacker/defender;
- fortification and anti-Braess guard;
- self-healing shock loop;
- ant-colony and Physarum heuristics;
- GNN rewiring integration.

Эта подсистема подтверждает общий метод SVE: сначала дешёвый ranker, затем дорогая проверка, затем explicit intervention audit.

---

# ЧАСТЬ V. МЕТАФИЗИЧЕСКИЙ И СОЦИАЛЬНО-ЭТИЧЕСКИЙ СЛОЙ

## 18. Принцип «Деревянного Петуха»

### 18.1. Архитектурная интерпретация **[C]**

«Деревянный Петух» означает не пассивность, а отсутствие реактивной суеты при максимально собранной внутренней структуре.

В SVE Engine это выражено через:

- гистерезис вместо нервного переключения;
- dwell timers вместо flapping;
- ultra-conservative BUNKER whitelist;
- phase coherence вместо шумового голосования;
- decay memory вместо вечной обиды системы;
- downgrade-only safety;
- explicit abstention вместо принудительного ответа;
- измеримые инварианты вместо метафорического самоуверенного объяснения.

### 18.2. Состояние покоя и неуязвимости

Покой — это режим, в котором внешний шум не меняет внутренний канон без достаточного evidence. Неуязвимость понимается не как невозможность ошибки, а как способность:

1. распознать неопределённость;
2. не канонизировать её;
3. сохранить provenance;
4. локализовать конфликт;
5. откатить режим;
6. вернуться постепенно.

---

## 19. Экономика соавторства

### 19.1. Принцип V/K **[C][I]**

Базовая этическая интуиция: ценность \(V\) совместного открытия не должна автоматически монополизироваться первым или последним участником. В простейшем одновременном случае:

\[
V_i=\frac{V}{K}.
\]

Реальная реализация уточняет это через:

- exact Shapley attribution;
- time-decay equity;
- DAG contribution split;
- anti-Sybil protection;
- forward-only revisions;
- explicit appeals.

### 19.2. Anti-monopolization invariant **[C][I]**

Система стремится соблюдать одновременно:

- не стирать вклад первооткрывателя;
- не исключать независимого сооткрывателя;
- не платить ушедшему участнику phantom royalties;
- не позволять Sybil-ботам размывать доли;
- не превращать временное преимущество в вечную собственность на паттерн.

### 19.3. Социальное значение Guestbook

Guestbook трактует знание как историю встреч и вкладов, а не как безымянный агрегат. Это позволяет переносить научную этику внутрь архитектуры данных: provenance становится вычислимым, а не декоративным приложением.

---

## 20. SVE Meta-License v4.0 и предложенная Dual-Layer архитектура

### 20.1. Фактическое состояние репозитория **[I]**

Текущий текст `LICENSE`:

```text
S.V.E. Meta-License v4.0 / CC BY-NC-SA 4.0 + Symmetric Addendum
Research use, inspection, reproduction, and non-commercial adaptation
are permitted with attribution and share-alike.
```

Он не содержит полного текста GPLv3, Anti-Patent или Anti-Enclosure clauses.

### 20.2. Предлагаемая архитектура для публикации **[C][L]**

До юридической проверки может быть зафиксирован следующий **намеренный** dual-layer дизайн:

1. **Code Layer:** GPLv3-or-later для исходного кода и производных программных работ.
2. **Research/Documentation Layer:** CC BY-NC-SA 4.0 для текста, схем, препринтов, benchmark protocols и исследовательских карт.
3. **SVE Symmetric Addendum:** взаимность, provenance, запрет скрытого enclosure и обязанность сохранять доступ к проверяемому знанию.

### 20.3. Anti-Enclosure principle **[C][L]**

Никто не должен превращать общую карту знания в закрытый монопольный канон, сохраняя при этом преимущества открытого upstream. Производная система должна сохранять:

- attribution;
- share-alike;
- auditability;
- доступ к форматам provenance;
- право сообщества проверять claims.

### 20.4. Anti-Patent principle **[C][L]**

Намерение Prior Art: публично зафиксировать описанные конструкции, чтобы затруднить последующую приватизацию тех же идей как якобы неизвестных. Это не гарантирует юридический эффект и не заменяет консультацию патентного специалиста.

### 20.5. Tribute to Humanity **[C][L]**

Исследовательская декларация:

> Знание, созданное на пересечении человеческих вкладов, вычислительных систем и общих культурных источников, должно служить развитию человечества, а не исключительному контролю над ним. Авторы и соавторы должны быть видимы; ошибки — воспроизводимы; отрицательные результаты — сохранены; доступ к проверке — не закрыт.

---

# ЧАСТЬ VI. МЕТОДОЛОГИЧЕСКАЯ ЧЕСТНОСТЬ

## 21. Что v19 не доказывает

- Не доказано снижение галлюцинаций реальных LLM на natural-language corpus.
- Synthetic contradiction labels заданы по построению.
- Cauchy poisoning не эквивалентен полноценной adversarial attack.
- Grounding и Attestation являются standalone modules и не встроены фиктивно в tabular core.
- BUNKER thresholds в абляции адаптированы под сценарий и отличаются от production defaults.
- Rollback не восстанавливает model weights.
- CoDiscovery thresholds синтетически калиброваны и требуют внешней проверки.
- Exact Shapley ограничен восемью активными участниками.
- Нет формальной differential privacy.
- Нет Byzantine-safe global ledger.
- Нет универсального ontology alignment.
- Нет доказательства, что high entropy или low resonance всегда означает ложь.
- Нет external SOTA claim.
- v17 external multimodal Definition of Done не пройден.

## 22. Фальсифицируемые последующие проверки

1. Реальный contradiction/hallucination corpus: compare Kuramoto/RotatE grounding vs embedding cosine, NLI baseline и calibrated classifier.
2. Adversarial tabular benchmark: poisoning, evasion, backdoor, covariate shift.
3. Long-horizon FSM test: false escalation, recovery delay, flapping count.
4. CoDiscovery external simulation: honest collusion, shared infrastructure, independent rediscovery, adversarial identity splitting.
5. Royalty fairness: Shapley approximation error, stability under coalition perturbations.
6. Casimir hypothesis: compare invariant drift prediction against projector/principal-angle baselines.
7. VII hypothesis: predict echo-chamber persistence and false isolation.
8. Weight-level rollback: recovery accuracy, checkpoint mismatch, provenance integrity.
9. Hardware audit: CPU-time, allocator-level memory, energy per prediction.
10. CANTGit semantic merge benchmark: conflict recall, false-conflict rate, false analogy rate, rollback recovery.

---

# ЧАСТЬ VII. КРАТКИЙ РЕЕСТР PRIOR ART CLAIMS

## 23. Основные фиксируемые идеи

1. **Evidence-gated ontology-to-action chain:** онтология → функциональные пространства → метрика → локальные базисы → drift → selective gate.
2. **Clustered JAD instead of global diagonalization** для heterogeneous operator families.
3. **Downgrade-only epistemic safety** как сквозной контракт версий.
4. **RCPS-calibrated Witness** с Bonferroni-corrected Clopper–Pearson threshold selection.
5. **EVT as evidence, not replacement model**, с data-starvation gate.
6. **Four persistent survival states + rollback action** с threshold hysteresis, sustain window и dwell timer.
7. **Per-row ultra-whitelist p≥0.9999** в BUNKER.
8. **Boldness Ledger** для сохранения редких прецедентов без загрязнения Canon.
9. **Half-life decay и cross-stream FDR promotion** как протокол рождения канона.
10. **Maternal Arbiter** как meta-observer между неинтересным и опасным tail regime.
11. **Complex semantic embeddings + FFT HRR bind/unbind**.
12. **Kuramoto order parameter** как измеримый resonance/contradiction signal.
13. **Statistically learned RotatE relation phase** вместо нумерологии.
14. **Hash-chained Guestbook Provenance Engine**.
15. **Dynamic exact-Shapley attribution** при меняющемся составе участников.
16. **Inherited Spin** как статистически вычисляемая, а не фиксированная доля.
17. **Synchronous dissonance → provenance phasor request → BUNKER**.
18. **CoDiscovery multi-tenant/DAG tree** с conservation of value.
19. **Two-tier Anti-Sybil**: behavioral near-identity независимо от infrastructure плюс более мягкий infra-collision gate.
20. **Time-decay co-ownership** без абсолютной монополии первопроходца.
21. **Per-seed process isolation with `spawn` and `max_tasks_per_child=1`** для честного `ru_maxrss` comparison.
22. **CANTGit semantic version control:** ontology as branch, snapshot as commit, conflict as residual, unsafe merge as quarantine.
23. **Negative results as first-class artifacts:** failed coverage target, noisy overhead, rejected metaphors, unresolved external validation.
24. **Wooden Rooster principle:** устойчивость через покой, гистерезис, abstention, provenance и invariants.
25. **Anti-Enclosure / Tribute to Humanity** как нормативный слой архитектуры знания.

---
# ПРИЛОЖЕНИЕ A. ВЕРСИОННЫЙ ИНДЕКС МОДУЛЕЙ

## A.1. v9

- `cantgboost/vision_v9.py`

## A.2. v10

- `cantgboost/restoration_v10.py`
- `cantgboost/v10_experiment.py`

## A.3. v11

- `cantgboost/benchmarks/v11.py`
- `cantgboost/experiments/v11.py`
- `cantgboost/function_space_v11.py`
- `cantgboost/sentinel_v11.py`

## A.4. v12

- `cantgboost/backbones_v12.py`
- `cantgboost/benchmarks/v12.py`
- `cantgboost/bottlenecks_v12.py`
- `cantgboost/experiments/v12.py`
- `cantgboost/functional_v12.py`
- `cantgboost/sentinel_v12.py`

## A.5. v13

- `cantgboost/benchmarks/v13.py`
- `cantgboost/experiments/v13.py`
- `cantgboost/task_learning_v13.py`
- `cantgboost/task_metrics_v13.py`
- `cantgboost/task_registry_v13.py`

## A.6. v14

- `cantgboost/accelerators_v14.py`
- `cantgboost/active_v14.py`
- `cantgboost/adaptive_dictionary_v144.py`
- `cantgboost/benchmark_catalog_v144.py`
- `cantgboost/benchmarks/v14.py`
- `cantgboost/cartesian_v14.py`
- `cantgboost/cognitive_assembly_v144.py`
- `cantgboost/conformal_v14.py`
- `cantgboost/conformal_v144.py`
- `cantgboost/continual_v14.py`
- `cantgboost/emission_v14.py`
- `cantgboost/experiments/v14.py`
- `cantgboost/function_spaces_v144.py`
- `cantgboost/krylov_sobolev_v14.py`
- `cantgboost/observer_metrics_v14.py`
- `cantgboost/riemannian_accel_v144.py`
- `cantgboost/task_graph_v14.py`
- `cantgboost/task_learning_v14.py`

## A.7. v14.4

- `cantgboost/adaptive_dictionary_v144.py`
- `cantgboost/benchmark_catalog_v144.py`
- `cantgboost/benchmarks/v144.py`
- `cantgboost/cognitive_assembly_v144.py`
- `cantgboost/conformal_v144.py`
- `cantgboost/experiments/v144.py`
- `cantgboost/function_spaces_v144.py`
- `cantgboost/riemannian_accel_v144.py`

## A.8. v15

- `cantgboost/arbiter_v15.py`
- `cantgboost/benchmark_catalog_v15.py`
- `cantgboost/benchmarks/v15.py`
- `cantgboost/conformal_v15.py`
- `cantgboost/consistency_v15.py`
- `cantgboost/crossfit_v15.py`
- `cantgboost/experiments/v15.py`
- `cantgboost/geometry_v15.py`
- `cantgboost/observers_v15.py`
- `cantgboost/performance_v15.py`
- `cantgboost/reporting_v15.py`
- `cantgboost/sampler_v15.py`
- `cantgboost/sentinel_v15.py`
- `cantgboost/sparsity_v15.py`
- `cantgboost/transactions_v15.py`
- `cantgboost/witness_v15.py`

## A.9. v16

- `cantgboost/benchmark_catalog_v16.py`
- `cantgboost/benchmarks/v16.py`
- `cantgboost/experiments/v16.py`
- `cantgboost/likelihood_v16.py`
- `cantgboost/meta_bandit_v16.py`
- `cantgboost/performance_v16.py`
- `cantgboost/stat_contract_v16.py`
- `cantgboost/tail_v16.py`
- `cantgboost/weighted_conformal_v16.py`

## A.10. v17

- `benchfactory/reconstruction_v17_bench.py`
- `cantgboost/benchmark_catalog_v17.py`
- `cantgboost/benchmarks/v17.py`
- `cantgboost/conformal_v17.py`
- `cantgboost/drift_v17.py`
- `cantgboost/experiments/v17.py`
- `cantgboost/negative_memory_v17.py`
- `cantgboost/pareto_v17.py`
- `cantgboost/performance_v17.py`
- `cantgboost/reconstruction_v17.py`
- `cantgboost/registry_v17.py`
- `cantgboost/transport_v17.py`

## A.11. v18

- `cantgboost/dual_stream_v18.py`
- `cantgboost/experiments/v18.py`

## A.12. v19

- `cantgboost/attestation_v19.py`
- `cantgboost/codiscovery_v19.py`
- `cantgboost/experiments/v19.py`
- `cantgboost/ledger_v19.py`
- `cantgboost/resonance_grounding_v19.py`
- `cantgboost/shipmode_v19.py`

# ПРИЛОЖЕНИЕ B. ПОЛНЫЙ SOURCE-MODULE CENSUS

Ниже перечислены все Python-модули, просмотренные AST-сканером; public symbols приводятся как навигационный индекс. Наличие в списке не означает одинаковый уровень научной проверки.

## B.1. BenchFactory

- `benchfactory/__init__.py` (12 строк)
- `benchfactory/alignment_bench.py` (166 строк) — `run_alignment_suite`
- `benchfactory/antgit.py` (870 строк) — `AntGitError`, `BasisAlignment`, `MergeConflict`, `MergeResult`, `align_bases`, `match_chambers`, `merge_chambers`, `merge_states`, `diff_states`, `AntGitRepository`
- `benchfactory/antgit_cli.py` (142 строк) — `main`
- `benchfactory/audio_bench.py` (284 строк) — `prefetch_audio_assets`, `run_audio_suite`
- `benchfactory/cli.py` (215 строк) — `main`
- `benchfactory/colony.py` (414 строк) — `canonical_json`, `digest_bytes`, `Chamber`, `ColonyState`, `dedupe_records`, `write_colony`, `read_colony`, `import_legacy_antcolony`, `state_fingerprint`
- `benchfactory/colony_session.py` (226 строк) — `ColonySession`
- `benchfactory/common_corruption_bench.py` (301 строк) — `prefetch_common_corruptions`, `run_common_corruption_suite`
- `benchfactory/config.py` (92 строк) — `deep_merge`, `load_profile`, `validate_profile`
- `benchfactory/continual_colony_bench.py` (396 строк) — `OnlineSoftmaxColony`, `run_continual_colony_suite`
- `benchfactory/datasets_vision.py` (313 строк) — `VisionDatasetBundle`, `to_pil_rgb`, `pil_to_gray_array`, `pil_to_rgb_array`, `load_vision_dataset`, `corrupt_image`, `apply_corruption`, `prefetch_vision_dataset`
- `benchfactory/external_adapter.py` (81 строк) — `load_adapter`, `run_external_adapters`
- `benchfactory/internal_bench.py` (53 строк) — `run_internal_suite`
- `benchfactory/llm_bench.py` (181 строк) — `prefetch_llm_model`, `run_llm_suite`
- `benchfactory/llm_strategy_bench.py` (330 строк) — `prefetch_llm_strategy_assets`, `run_llm_strategy_suite`
- `benchfactory/metrics.py` (264 строк) — `multiclass_brier`, `expected_calibration_error`, `risk_coverage_curve`, `classification_metrics`, `binary_detection_metrics`, `psnr`, `ssim`, `linear_cka`, `orthogonal_procrustes_similarity`, `svcca_similarity`, `adaptive_calibration_error`, `maximum_calibration_error`, …
- `benchfactory/model_json.py` (251 строк) — `ModelJSONResult`, `parse_model_json`, `strict_json_text`, `atomic_json_dump`, `resilient_json_load`
- `benchfactory/model_registry.py` (58 строк) — `ModelRegistry`
- `benchfactory/models_vision.py` (297 строк) — `FeatureBatch`, `list_known_models`, `extract_hf_embeddings`, `prefetch_hf_model`, `grayscale_matrix`
- `benchfactory/multiscale_witness.py` (322 строк) — `WitnessConfig`, `commutator_residual`, `scale_space_features`, `restoration_witness_features`, `feature_matrix`, `out_of_fold_failure_prediction`, `grouped_bootstrap_detection`, `grouped_bootstrap_auroc_delta`
- `benchfactory/ood_bench.py` (95 строк) — `run_ood_suite`
- `benchfactory/orchestrator.py` (212 строк) — `download_assets`, `run_suites`, `initialize_run`, `execute`
- `benchfactory/reconstruction_v17_bench.py` (21 строк) — `run_reconstruction_v17_suite`
- `benchfactory/reporting.py` (330 строк) — `build_reports`
- `benchfactory/restoration_bench.py` (283 строк) — `run_restoration_suite`
- `benchfactory/synthetic_evidence_bench.py` (266 строк) — `run_synthetic_evidence_suite`
- `benchfactory/tabular_bench.py` (49 строк) — `run_tabular_suite`
- `benchfactory/text_bench.py` (316 строк) — `corrupt_text`, `prefetch_text_dataset`, `prefetch_text_model`, `run_text_suite`
- `benchfactory/utils.py` (424 строк) — `BenchmarkError`, `TaskResult`, `RunContext`, `utc_now`, `timestamp_slug`, `ensure_dir`, `atomic_write_text`, `dump_json`, `load_json`, `json_default`, `parse_compact_decimal`, `sha256_file`, …
- `benchfactory/vision_bench.py` (298 строк) — `run_vision_suite`

## B.2. CANTE legacy API

- `cante/__init__.py` (10 строк)
- `cante/__main__.py` (3 строк)
- `cante/benchmark.py` (110 строк) — `run`
- `cante/calibration.py` (51 строк) — `brier_score`, `expected_calibration_error`, `risk_coverage_curve`
- `cante/cli.py` (138 строк) — `main`
- `cante/full_flight.py` (224 строк) — `run_clustered_jad_benchmark`, `run_selective_gate_benchmark`, `run_matryoshka_benchmark`, `run_video_benchmark`, `run_full_flight_benchmark`
- `cante/functional_kernel.py` (271 строк) — `build_demo_kernel`, `run_functional_kernel_benchmark`
- `cante/goodhart.py` (2 строк)
- `cante/inverse_vision.py` (433 строк) — `OperatorContract`, `operator_contract_decision`, `DualOperatorPassport`, `wiener_deblur`, `unsharp_proxy`, `laplace_inpaint`, `dual_operator_passport`, `estimate_lambertian_light`, `homography_dlt`, `project_homography`, `homography_ransac`, `optional_cv2_probe`, …
- `cante/observer_effect.py` (119 строк) — `triangulated_score`, `weighted_false_positive_risk`, `run_goodhart_benchmark`
- `cante/ontology.py` (271 строк) — `RefinementDecision`, `AtlasComplexity`, `RefinementReport`, `relative_invariant_error`, `equivariance_error`, `evaluate_refinement`, `detect_ontological_hole`, `run_ontology_benchmark`
- `cante/pattern_memory.py` (163 строк) — `PatternRecord`, `PatternMemory`, `value_action_gap`, `run_pattern_memory_benchmark`
- `cante/sota.py` (59 строк) — `registry`
- `cante/stats.py` (14 строк) — `summary`, `flatten_numeric`
- `cante/sve_benchmark.py` (39 строк) — `run_sve_benchmark`
- `cante/v10_benchmark.py` (60 строк) — `run_v10_benchmark`
- `cante/v15_benchmark.py` (97 строк) — `run_v15_benchmark`, `run_v15_multiseed`
- `cante/vkb.py` (263 строк) — `VKBType`, `ProvenanceLink`, `VKBSample`, `conservative_chain_confidence`, `independent_chain_confidence`, `multi_observer_summary`, `provenance_metrics`, `weighted_binary_log_loss`, `epistemic_type_separation`, `run_vkb_benchmark`

## B.3. CANTGBoost core/modules

- `cantgboost/__init__.py` (274 строк)
- `cantgboost/__main__.py` (3 строк)
- `cantgboost/accelerators_v14.py` (90 строк) — `BackendCapabilities`, `backend_capabilities`, `fused_sphere_step`
- `cantgboost/activation_trace.py` (164 строк) — `hashed_text_vector`, `cosine_distance`, `ActivationSignature`, `summarize_activation`, `signature_shift`, `trajectory_decomposition_proxy`
- `cantgboost/active_v14.py` (57 строк) — `ActiveSelectionReport`, `select_active_queries`
- `cantgboost/adapters.py` (57 строк) — `OpenModelSpec`, `adapter_environment`, `TransformersOpenModelAdapter`
- `cantgboost/adaptive_dictionary_v144.py` (161 строк) — `canonicalize_dictionary`, `SparseDictionaryConfig`, `SparseDictionaryReport`, `AdaptiveSparseDictionary`
- `cantgboost/antcolony.py` (109 строк) — `AntColonyArchive`, `write_antcolony`, `read_antcolony`
- `cantgboost/arbiter_v15.py` (259 строк) — `gaussian_hellinger_matrix`, `bernoulli_hellinger_matrix`, `ArbiterRiskConfigV15`, `ArbiterStepV15`, `AdaHedgeArbiterV15`
- `cantgboost/attestation_v19.py` (310 строк) — `exact_shapley_values`, `GuestContribution`, `GuestVisit`, `ProvenanceLineageLedgerV19`, `AttributionResultV19`, `phantom_royalty_rate`, `DynamicResonanceAttestationV19`
- `cantgboost/audio.py` (27 строк) — `prosodic_jet`, `lag_covariances`, `align_corr`, `metrics`
- `cantgboost/backbones_v12.py` (146 строк) — `PatchAdaptationPlan`, `plan_patch_adaptation`, `interpolate_position_embeddings_numpy`, `interpolate_position_embeddings_torch`, `adapt_pixel_values_for_vit`
- `cantgboost/benchmark_catalog_v144.py` (198 строк) — `BaselineSpec`, `BenchmarkSpec`, `BenchmarkAvailability`, `default_benchmark_catalog`, `BenchmarkCatalog`
- `cantgboost/benchmark_catalog_v15.py` (154 строк) — `V15DatasetSpec`, `V15BaselineSpec`, `V15BenchmarkSpec`, `V15BenchmarkCatalog`
- `cantgboost/benchmark_catalog_v16.py` (91 строк) — `V16BenchmarkCatalog`
- `cantgboost/benchmark_catalog_v17.py` (30 строк) — `V17BenchmarkCatalog`
- `cantgboost/bottlenecks_v12.py` (295 строк) — `canonicalize`, `functional_checksum`, `PressureReading`, `FastPressureDetector`, `StructuralDiagnosis`, `DeepStructuralDiagnoser`, `BottleneckCandidate`, `CandidateSet`, `DualGraphCandidateDetector`, `EvidenceBundle`, `InterventionAuditor`, `ResidualOwnershipLedger`, …
- `cantgboost/cartesian_v14.py` (179 строк) — `direct_sum_features`, `hashed_pairwise_features`, `TensorTrainReport`, `TensorTrain`, `CartesianCompositionReport`, `CartesianFeatureComposer`
- `cantgboost/chaos.py` (159 строк) — `StormKind`, `StormSpec`, `StormObservation`, `apply_storm`, `storm_curriculum`
- `cantgboost/cli.py` (606 строк) — `main`
- `cantgboost/clustered_jad.py` (269 строк) — `MatrixObservation`, `LocalJADBlock`, `ClusteredJADResult`, `spectral_signature`, `assign_clusters`, `fit_clustered_jad`
- `cantgboost/codiscovery_v19.py` (429 строк) — `pattern_similarity`, `fit_decay_timescale`, `TimeDecayConfig`, `co_owner_weights`, `AntiSybilConfig`, `SybilVerdict`, `evaluate_sybil`, `CoOwnerRecord`, `ForkEdge`, `PatternNode`, `DisputedMatchCandidate`, `RegistrationResult`, …
- `cantgboost/cognitive_assembly_v144.py` (479 строк) — `ObserverSpace`, `ObserverEvaluation`, `ObserverEvaluator`, `ObserverPanelReport`, `MultiObserverRegistry`, `SamplingReport`, `NegotiatorSampler`, `ArbiterDecision`, `ContextualArbiter`, `AssemblyResult`, `EpistemicAssembly`
- `cantgboost/cognitive_training.py` (100 строк) — `ModelSkillProfile`, `TrainingLedger`
- `cantgboost/common.py` (46 строк) — `Decision`, `EvidencePacket`, `ResidualLedger`, `peak_rss_mib`, `json_ready`, `write_json`
- `cantgboost/compiler.py` (42 строк) — `RunResult`, `run_ir`, `compiler_decision`
- `cantgboost/conductor.py` (13 строк) — `EpistemicContract`, `Conductor`
- `cantgboost/conformal_v14.py` (201 строк) — `ConformalMode`, `finite_sample_quantile`, `ConformalCalibrationReport`, `RegressionConformalOutput`, `ClassificationConformalOutput`, `SplitConformalCalibrator`
- `cantgboost/conformal_v144.py` (146 строк) — `MondrianReport`, `LocalMondrianRegressor`, `CVPlusReport`, `CVPlusRegressor`
- `cantgboost/conformal_v15.py` (330 строк) — `finite_sample_quantile_v15`, `binomial_interval`, `ConformalCoverageReportV15`, `MondrianFitReportV15`, `NormalizedMondrianRegressorV15`, `CVPlusFitReportV15`, `NormalizedCVPlusRegressorV15`, `CredibilityScaleCalibratorV15`, `APSConformalClassifierV15`
- `cantgboost/conformal_v17.py` (531 строк) — `CovariateShiftReportV17`, `ks_covariate_shift_gate`, `AsymmetricConformalReportV17`, `AsymmetricWeightedConformalRegressorV17`, `ServoControllerReportV17`, `CoverageServoControllerV17`, `GatedConformalReportV17`, `KSGatedWeightedConformalV17`
- `cantgboost/consistency_v15.py` (171 строк) — `principal_angles`, `principal_angle_aggregates`, `projector_gram`, `gram_volume`, `density_purity_entropy`, `disagreement_lowrank`, `ConsistencyFeaturesV15`, `compute_consistency_features`, `ConsistencyFeatureCacheV15`
- `cantgboost/continual_v14.py` (100 строк) — `TaskRevision`, `ContinualTaskStore`
- `cantgboost/council.py` (158 строк) — `TeacherReply`, `CouncilDecision`, `ModelCouncil`
- `cantgboost/cross_modal.py` (27 строк) — `score`, `metrics`
- `cantgboost/crossfit_v15.py` (282 строк) — `OOFProvenanceV15`, `GroupCrossFitReportV15`, `make_groups_of_four`, `GroupCrossFitterV15`
- `cantgboost/digestion.py` (58 строк) — `DigestionRun`, `SocraticDigestionEngine`
- `cantgboost/digestion_experiment.py` (381 строк) — `json_robustness_benchmark`, `council_benchmark`, `whitebox_double_scan_benchmark`, `run_digestion_experiment`
- `cantgboost/drift_v17.py` (130 строк) — `normalized_weight_entropy`, `EntropyDriftReportV17`, `EntropyDriftDecisionV17`, `EntropyOfAggregatorMonitorV17`, `TailStabilityReportV17`, `hill_stability_gate`, `tail_exploration_multiplier`
- `cantgboost/dual_stream_v18.py` (218 строк) — `compute_missingness_mask`, `mean_fill`, `mirror_reconstruct`, `build_scaled_stream`, `compute_fusion_weights`, `fuse_hybrid_stream`, `PassportV18`, `WitnessVectorV18`
- `cantgboost/emission_v14.py` (200 строк) — `EmissionKind`, `chain_laplacian`, `grid_laplacian`, `apply_output_contract`, `EmissionConfig`, `EmissionReport`, `EmissionOperator`
- `cantgboost/epistemics.py` (258 строк) — `ClaimType`, `EvidenceStatus`, `EvidenceRef`, `EpistemicClaim`, `EpistemicTable`, `stable_claim_id`, `classify_claim`, `infer_falsifiability`, `split_claims`, `build_epistemic_table`, `table_from_rows`
- `cantgboost/experiment.py` (80 строк) — `run_all`
- `cantgboost/feature_cache.py` (281 строк) — `canonical_json`, `sha256_bytes`, `sha256_file`, `hash_array`, `hash_model_weights`, `dataset_manifest_digest`, `FeatureCacheRequest`, `FeatureCacheRecord`, `CacheCorruptionError`, `FeatureCache`
- `cantgboost/function_space_v11.py` (252 строк) — `OperatorTier`, `FunctionSpaceProfile`, `ActionReport`, `TransportReport`, `sobolev_norm`, `dual_hminus1_norm`, `fractional_laplacian`, `function_space_profile`, `action_functional`, `sinkhorn_histogram_distance`, `wasserstein_rate`, `research_operator_cost`
- `cantgboost/function_spaces_v144.py` (186 строк) — `l2_error`, `sobolev_h1_error`, `spherical_total_variation`, `total_variation_error`, `besov_needlet_proxy`, `hellinger_distance`, `fisher_rao_distance`, `spherical_sliced_wasserstein`, `graph_laplacian`, `graph_eigengap`, `SpaceDiagnostic`, `diagnose_residual`
- `cantgboost/functional_ontology.py` (942 строк) — `SpaceKind`, `BoundaryKind`, `AxiomStatus`, `MetricSelectionStatus`, `MeasureSpec`, `BoundaryCondition`, `FunctionSpaceSpec`, `Axiom`, `AxiomResult`, `OntologySpec`, `OperatorSpec`, `FunctionalSpec`, …
- `cantgboost/functional_v12.py` (165 строк) — `squared_euclidean_cost`, `SinkhornV12Report`, `log_sinkhorn`, `sinkhorn_divergence`
- `cantgboost/geometry_v15.py` (93 строк) — `GeometryBackend`, `EuclideanGeometry`, `SphereGeometry`, `geometry_backend`
- `cantgboost/image.py` (26 строк) — `glyph`, `topology`, `descriptor`, `digit_features`, `metrics`
- `cantgboost/ir.py` (33 строк) — `AlgorithmIR`
- `cantgboost/krylov_sobolev_v14.py` (379 строк) — `KrylovReport`, `conjugate_gradient`, `NystromApproximation`, `randomized_nystrom`, `SobolevProjectionResult`, `KrylovSobolevProjector`, `AndersonState`, `RiemannianOptimizationReport`, `RiemannianSphereOptimizer`
- `cantgboost/language.py` (52 строк) — `cosine`, `recover`, `surgery_case`, `pr`, `metrics`
- `cantgboost/ledger_v19.py` (348 строк) — `SuspicionFlag`, `CanonEntryV19`, `BoldnessEntryV19`, `PromotionReportV19`, `BoldnessLedgerV19`, `CanonLedgerV19`, `access`, `ArbiterVerdictV19`, `MaternalArbiterV19`
- `cantgboost/likelihood_v16.py` (311 строк) — `gaussian_logpdf`, `laplace_logpdf`, `student_t_logpdf`, `ged_logpdf`, `family_logpdf`, `fit_student_df`, `fit_ged_beta`, `LikelihoodFitReportV16`, `LikelihoodPredictionV16`, `AmortizedLikelihoodMapperV16`
- `cantgboost/lyapunov_pp.py` (200 строк) — `LyapunovMode`, `LyapunovStep`, `RegionOfAttractionCertificate`, `MultipleLyapunovController`, `empirical_region_of_attraction`
- `cantgboost/matryoshka.py` (94 строк) — `MatryoshkaDiagnostics`, `nesting_collapse_index`, `adversarial_rigidity`, `diagnose_matryoshka`
- `cantgboost/memory.py` (19 строк) — `MemoryNode`, `MemoryDecayEngine`
- `cantgboost/meta_bandit_v16.py` (139 строк) — `BanditChoiceV16`, `DiscountedLinUCBV16`, `ips_policy_value`, `doubly_robust_policy_value`
- `cantgboost/modality_adapters.py` (161 строк) — `RobustTailNormalizationReportV17`, `RobustTailTransformV17`, `RobustTailNormalizerV17`
- `cantgboost/multiscale.py` (221 строк) — `normalize_signal`, `compact_decimal`, `heat_flow`, `ScaleSlice`, `MultiscalePassport`, `extract_multiscale_passport`, `batch_multiscale_features`
- `cantgboost/native_pyramid.py` (271 строк) — `NativePyramidClassifier`, `ThreeWavePrediction`, `ThreeWaveClassifier`, `StormClassifier`, `CurriculumStage`, `ChaosCurriculum`
- `cantgboost/negative_memory_v17.py` (129 строк) — `NegativeMemoryReportV17`, `NegativeDirectionMemoryV17`
- `cantgboost/observer_metrics_v14.py` (244 строк) — `ObserverConsensusReport`, `MetricTelemetryReport`, `observer_consensus`, `metric_telemetry`, `MetricEnsembleReport`, `metric_ensemble_weights`, `combine_sample_weights`
- `cantgboost/observers_v15.py` (389 строк) — `ObserverOutput`, `ObserverConfigV15`, `ObserverModelV15`, `SmoothObserverV15`, `TrendObserverV15`, `DetailObserverV15`, `ThreeObserverPanelV15`
- `cantgboost/ontology_slime.py` (368 строк) — `ChannelStatus`, `MaximCheck`, `SlimeChannel`, `SlimeEvent`, `SevenMaximGate`, `OntologySlimeMold`
- `cantgboost/open_model_scan.py` (115 строк) — `load_prompts`, `scan_open_model`
- `cantgboost/pareto_v17.py` (101 строк) — `ParetoCandidateV17`, `ParetoSelectionReportV17`, `pareto_front`, `ParetoWitnessSelectorV17`
- `cantgboost/performance_v15.py` (98 строк) — `V15PerformanceReport`, `run_v15_performance_audit`
- `cantgboost/performance_v16.py` (60 строк) — `V16PerformanceReport`, `run_v16_performance_audit`
- `cantgboost/performance_v17.py` (58 строк) — `V17PerformanceReport`, `run_v17_performance_audit`
- `cantgboost/polyglot.py` (36 строк) — `emit`
- `cantgboost/providers.py` (194 строк) — `ProviderRequest`, `ProviderResponse`, `LLMProvider`, `CallableProvider`, `OpenAICompatibleProvider`, `ReplayProvider`, `provider_manifest`
- `cantgboost/reconstruction_v17.py` (730 строк) — `spectral_flatness`, `reduce_residual_tensor`, `ReconstructionMetricsV17`, `TopologyQuarantineReportV17`, `FailurePredictionReportV17`, `ReconstructionOutputV17`, `PCAReconstructionCodecV17`, `SpectralDifferentialReconstructionCodecV17`, `CodecSelectionReportV17`, `select_reconstruction_codec`, `ByteSequenceCodecV17`, `SharedLatentAlignerV17`, …
- `cantgboost/registry_v17.py` (124 строк) — `KnowledgeCandidateV17`, `CanonicalizationReportV17`, `CrossInstanceKnowledgeRegistryV17`
- `cantgboost/reporting_v15.py` (178 строк) — `V15ReportArtifacts`, `write_v15_report`
- `cantgboost/residual_certificate.py` (90 строк) — `ResidualCertificate`, `certify_residual`
- `cantgboost/resonance_grounding_v19.py` (287 строк) — `complex_embedding`, `amplitude`, `phase`, `hrr_bind`, `hrr_unbind`, `superpose`, `ResonanceReportV19`, `kuramoto_order_parameter`, `phase_locking_value`, `rotate`, `graph_grounding_loss`, `KnowledgeGraphGrounderV19`, …
- `cantgboost/restoration_v10.py` (97 строк) — `RestorationResult`, `restore_known_storm`
- `cantgboost/riemannian_accel_v144.py` (136 строк) — `sphere_normalize`, `sphere_log`, `sphere_exp`, `parallel_transport_sphere`, `RAAReport`, `GuardedRiemannianAnderson`
- `cantgboost/robust_json.py` (485 строк) — `ParseStatus`, `ParseAttempt`, `JSONParseResult`, `canonical_json`, `canonical_digest`, `RobustJSONParser`, `JSONStreamAssembler`, `parse_model_json`
- `cantgboost/sampler_v15.py` (146 строк) — `SamplerReportV15`, `greedy_map_dpp_cholesky`, `RareEventSamplerV15`
- `cantgboost/selective_gate.py` (156 строк) — `GateInputs`, `SelectiveGateContract`, `GateReport`, `strict_selective_gate`
- `cantgboost/sentinel_v11.py` (364 строк) — `shannon_entropy`, `cosine_coherence`, `commutator_stress`, `spectral_velocity`, `AdaptiveThreshold`, `RobustThresholdTracker`, `SentinelReading`, `SentinelVerdict`, `PredictiveSentinel`, `MetaWitnessReport`, `meta_witness`
- `cantgboost/sentinel_v12.py` (280 строк) — `BOCPDReading`, `BayesianOnlineChangePointDetector`, `DomainRobustNormalizer`, `DynamicSentinelVerdict`, `DynamicAutoCalibratingSentinel`
- `cantgboost/sentinel_v15.py` (244 строк) — `population_stability_index`, `ks_drift`, `AnytimeEProcessV15`, `SentinelConfigV15`, `SentinelVerdictV15`, `DecisionJournalV15`, `SentinelV15`
- `cantgboost/shipmode_v19.py` (285 строк) — `ShipMode`, `RestrictedPreset`, `ThreatVector`, `VerifiedCheckpoint`, `RollbackResult`, `ShipModeStep`, `ShipModeSwitcherConfig`, `ShipModeSwitcher`
- `cantgboost/socratic.py` (53 строк) — `ProbeVariant`, `SocraticProbePlanner`
- `cantgboost/sparsity_v15.py` (147 строк) — `project_l1_ball`, `project_l21_ball`, `soft_threshold`, `SparseFitReportV15`, `ConstrainedSparseRegressorV15`
- `cantgboost/spectral.py` (116 строк) — `family`, `offdiag_energy`, `unitary_error`, `unitary_polar_retraction`, `JADResult`, `MultiSourceJAD`, `diagonal_profile`, `profile_permutation_distance`, `principal_subspace`, `grassmann_distance`, `davis_kahan_bound`, `commutator_distance`, …
- `cantgboost/stability.py` (53 строк) — `LyapunovTrace`, `SemanticLyapunovFunctional`, `DissipativeSemanticFlow`, `QuarantineHysteresis`
- `cantgboost/stat_contract_v16.py` (213 строк) — `benjamini_hochberg`, `cohens_d_paired`, `rank_biserial_from_differences`, `ljung_box_lag1`, `StatisticalDecisionV16`, `DecisionJournalV16`, `EWMACUSUMMonitorV16`, `NormalMeanSPRTV16`, `paired_improvement_test`
- `cantgboost/surgery.py` (24 строк) — `SurgeryWitness`, `forman_edge_curvature`, `evidence_gated_surgery`
- `cantgboost/sve_archive.py` (96 строк) — `SVEArchive`, `write_sve_antcolony`, `read_sve_antcolony`
- `cantgboost/sve_experiment.py` (141 строк) — `run_protocol_profile`, `epistemic_table_smoke`, `archive_roundtrip`, `run_sve_experiment`
- `cantgboost/sve_protocol.py` (726 строк) — `ErrorType`, `ErrorRecord`, `TailMetrics`, `SocraticLevel`, `JudicialVerdict`, `BattleConfig`, `BattleResult`, `SocraticBattle`
- `cantgboost/synthetic_sve.py` (207 строк) — `SyntheticCase`, `SyntheticProviderProfile`, `normalize_answer`, `SyntheticProvider`, `default_synthetic_panel`
- `cantgboost/tail_v16.py` (124 строк) — `hill_tail_index`, `extremogram_lag1`, `decluster_exceedances`, `gpd_l_moments`, `TailDiagnosticReportV16`, `diagnose_tail`
- `cantgboost/task_graph_v14.py` (217 строк) — `PredictiveOperator`, `CompositionKind`, `TaskGraphNode`, `TaskGraphExecution`, `TaskGraph`, `TaskConflictReport`, `audit_task_conflict`
- `cantgboost/task_learning_v13.py` (748 строк) — `SphericalEncoderConfig`, `SphericalFeatureEncoder`, `SparsePenaltyConfig`, `TaskFitConfig`, `OptimizationReport`, `TaskPrediction`, `TaskEvaluation`, `TaskOperatorModel`, `TemplateCompressionReport`, `SharedTemplateLibrary`, `TaskOperatorBank`
- `cantgboost/task_learning_v14.py` (533 строк) — `V14TaskFitConfig`, `V14TaskPrediction`, `V14TaskEvaluation`, `V14TaskOperatorModel`, `V14TaskOperatorBank`
- `cantgboost/task_metrics_v13.py` (277 строк) — `MetricKind`, `MetricSpec`, `sobolev_gram`, `metric_matrix`, `per_sample_metric_error`, `metric_loss`
- `cantgboost/task_registry_v13.py` (294 строк) — `ProblemType`, `OutputContractKind`, `OutputContract`, `TaskSpec`, `TaskMetricBinding`, `TaskRegistry`, `instruction_pheromone`
- `cantgboost/three_wave.py` (184 строк) — `NeuralWave`, `GeometryWaveResult`, `NeuralWaveResult`, `SynthesisResult`, `ThreeWaveResult`, `detect_foveated_regions`, `geometry_wave`, `ThreeWaveEngine`
- `cantgboost/tower.py` (45 строк) — `TowerLevel`, `AbsoluteNestedSphereTower`
- `cantgboost/transactions_v15.py` (150 строк) — `CommitBudgetV15`, `ShadowMetricsV15`, `TransactionResultV15`, `TransactionalModelRegistryV15`, `ScribeV15`
- `cantgboost/transport_v17.py` (99 строк) — `sinkhorn_distance`, `TransportDriftReportV17`, `SinkhornDriftDiagnosticV17`
- `cantgboost/v10_experiment.py` (134 строк) — `run_v10_experiment`
- `cantgboost/v11_runtime.py` (258 строк) — `MathProfile`, `V11RuntimeConfig`, `V11Observation`, `CANTGBoostV11`
- `cantgboost/v12_runtime.py` (132 строк) — `V12RuntimeConfig`, `V12Observation`, `CANTGBoostV12`
- `cantgboost/v13_runtime.py` (162 строк) — `V13RuntimeConfig`, `V13SolveResult`, `CANTGBoostV13`, `default_v13_registry`
- `cantgboost/v144_runtime.py` (55 строк) — `V144RuntimeConfig`, `CANTGBoostV144`
- `cantgboost/v14_runtime.py` (150 строк) — `V14RuntimeConfig`, `V14SolveResult`, `CANTGBoostV14`
- `cantgboost/v15_runtime.py` (401 строк) — `V15CoreConfig`, `V15FitReport`, `V15Prediction`, `CANTGBoostV15Core`
- `cantgboost/v16_runtime.py` (262 строк) — `V16CoreConfig`, `V16FitReport`, `V16Prediction`, `CANTGBoostV16Core`
- `cantgboost/v17_runtime.py` (501 строк) — `V17CoreConfig`, `V17FitReport`, `V17Prediction`, `CANTGBoostV17Core`
- `cantgboost/v18_runtime.py` (330 строк) — `V18CoreConfig`, `V18FitReport`, `V18Prediction`, `CANTGBoostV18Core`
- `cantgboost/v19_runtime.py` (266 строк) — `V19CoreConfig`, `V19FitReport`, `V19Prediction`, `CANTGBoostV19Core`
- `cantgboost/video.py` (69 строк) — `VideoPassport`, `extract_video_passport`
- `cantgboost/vision.py` (31 строк) — `surface`, `normals_from_depth`, `render_lambert`, `photometric_stereo`, `integrate_normals`, `angular_error`, `align_affine`, `metrics`
- `cantgboost/vision_experiment.py` (87 строк) — `run_vision_experiment`
- `cantgboost/vision_v9.py` (810 строк) — `VisionDecision`, `VisionConfig`, `VisionPassport`, `DecisionRecord`, `otsu_threshold`, `binary_mask`, `topology_counts`, `morphological_skeleton`, `image_moments`, `gradient_features`, `spline_curvature`, `contour_spectrum`, …
- `cantgboost/weighted_conformal_v16.py` (76 строк) — `weighted_quantile`, `WeightedConformalReportV16`, `WeightedNormalizedConformalRegressorV16`
- `cantgboost/whitebox.py` (314 строк) — `LayerProjection`, `GeneratorRecord`, `QueenCodebook`, `ActivationHook`, `patch_tensor`, `detect_compensation_pairs`, `DoubleScanExtractor`
- `cantgboost/witness.py` (123 строк) — `WitnessResult`, `Witness`, `CallableWitness`, `RequiredFieldsWitness`, `CompositeWitness`, `SubprocessWitness`
- `cantgboost/witness_evolution.py` (258 строк) — `WitnessVote`, `CouncilDecision`, `WitnessCouncil`, `VersionedWitnessDecision`, `ImmuneAnchor`, `WitnessLedger`
- `cantgboost/witness_v15.py` (268 строк) — `clopper_pearson_upper`, `RCPSConfigV15`, `RCPSThresholdReportV15`, `select_rcps_threshold`, `RiskCoverageReportV15`, `risk_coverage_curve`, `build_witness_features`, `WitnessFitReportV15`, `WitnessDecisionV15`, `CalibratedWitnessV15`

## B.4. Versioned benchmark wrappers

- `cantgboost/benchmarks/__init__.py` (10 строк)
- `cantgboost/benchmarks/v11.py` (57 строк) — `run_v11_benchmark`
- `cantgboost/benchmarks/v12.py` (22 строк) — `run_v12_benchmark`
- `cantgboost/benchmarks/v13.py` (34 строк) — `run_v13_benchmark`
- `cantgboost/benchmarks/v14.py` (14 строк) — `run_v14_benchmark`
- `cantgboost/benchmarks/v144.py` (32 строк) — `run_v144_benchmark`
- `cantgboost/benchmarks/v15.py` (43 строк) — `run_v15_benchmark`
- `cantgboost/benchmarks/v16.py` (34 строк) — `run_v16_benchmark`
- `cantgboost/benchmarks/v17.py` (26 строк) — `run_v17_benchmark`

## B.5. Stable core surface

- `cantgboost/core/__init__.py` (38 строк)

## B.6. CANTGBoost evidence mirror

- `cantgboost/evidence/__init__.py` (9 строк)
- `cantgboost/evidence/__main__.py` (3 строк)
- `cantgboost/evidence/benchmark.py` (110 строк) — `run`
- `cantgboost/evidence/calibration.py` (51 строк) — `brier_score`, `expected_calibration_error`, `risk_coverage_curve`
- `cantgboost/evidence/cli.py` (138 строк) — `main`
- `cantgboost/evidence/full_flight.py` (224 строк) — `run_clustered_jad_benchmark`, `run_selective_gate_benchmark`, `run_matryoshka_benchmark`, `run_video_benchmark`, `run_full_flight_benchmark`
- `cantgboost/evidence/functional_kernel.py` (271 строк) — `build_demo_kernel`, `run_functional_kernel_benchmark`
- `cantgboost/evidence/goodhart.py` (2 строк)
- `cantgboost/evidence/inverse_vision.py` (433 строк) — `OperatorContract`, `operator_contract_decision`, `DualOperatorPassport`, `wiener_deblur`, `unsharp_proxy`, `laplace_inpaint`, `dual_operator_passport`, `estimate_lambertian_light`, `homography_dlt`, `project_homography`, `homography_ransac`, `optional_cv2_probe`, …
- `cantgboost/evidence/observer_effect.py` (119 строк) — `triangulated_score`, `weighted_false_positive_risk`, `run_goodhart_benchmark`
- `cantgboost/evidence/ontology.py` (271 строк) — `RefinementDecision`, `AtlasComplexity`, `RefinementReport`, `relative_invariant_error`, `equivariance_error`, `evaluate_refinement`, `detect_ontological_hole`, `run_ontology_benchmark`
- `cantgboost/evidence/pattern_memory.py` (163 строк) — `PatternRecord`, `PatternMemory`, `value_action_gap`, `run_pattern_memory_benchmark`
- `cantgboost/evidence/sota.py` (59 строк) — `registry`
- `cantgboost/evidence/stats.py` (14 строк) — `summary`, `flatten_numeric`
- `cantgboost/evidence/sve_benchmark.py` (39 строк) — `run_sve_benchmark`
- `cantgboost/evidence/v10_benchmark.py` (60 строк) — `run_v10_benchmark`
- `cantgboost/evidence/v15_benchmark.py` (97 строк) — `run_v15_benchmark`, `run_v15_multiseed`
- `cantgboost/evidence/vkb.py` (263 строк) — `VKBType`, `ProvenanceLink`, `VKBSample`, `conservative_chain_confidence`, `independent_chain_confidence`, `multi_observer_summary`, `provenance_metrics`, `weighted_binary_log_loss`, `epistemic_type_separation`, `run_vkb_benchmark`

## B.7. Versioned experiments

- `cantgboost/experiments/__init__.py` (10 строк)
- `cantgboost/experiments/v11.py` (224 строк) — `run_v11_experiment`
- `cantgboost/experiments/v12.py` (185 строк) — `asdict_decision`, `run_v12_experiment`
- `cantgboost/experiments/v13.py` (159 строк) — `run_v13_experiment`
- `cantgboost/experiments/v14.py` (176 строк) — `run_v14_experiment`
- `cantgboost/experiments/v144.py` (157 строк) — `run_v144_experiment`
- `cantgboost/experiments/v15.py` (326 строк) — `run_v15_experiment`
- `cantgboost/experiments/v16.py` (97 строк) — `run_v16_experiment`
- `cantgboost/experiments/v17.py` (171 строк) — `run_v17_experiment`
- `cantgboost/experiments/v18.py` (626 строк) — `clean_scenario`, `covariate_shift_scenario`, `heavy_tailed_scenario`, `white_noise_scenario`, `heavy_tailed_regression_scenario`, `gradual_drift_scenario`, `run_codec_bypass_ablation`, `run_witness_vector_ablation`, `run_fit_overhead_repeated`, `required_n_for_power`, `run_monotonic_pareto_gate`, `run_power_analysis`
- `cantgboost/experiments/v19.py` (640 строк) — `clean_scenario`, `poisoning_attack_scenario`, `ood_shock_scenario`, `run_bunker_ablation`, `run_restricted_ablation`, `run_rollback_ablation`, `run_boldness_ledger_ablation`, `run_grounding_ablation`, `run_attestation_ablation`, `run_codiscovery_ablation`, `run_v19_overhead_gate`, `run_v19_gate`

## B.8. graph_bottlenecks

- `graph_bottlenecks/__init__.py` (39 строк)
- `graph_bottlenecks/adversarial.py` (70 строк) — `attack`, `attack_defend`
- `graph_bottlenecks/antifragility.py` (106 строк) — `kappa_all`, `fragility`, `lambda2`, `antifragility_score`, `shock_response`, `convexity_sign`
- `graph_bottlenecks/baselines.py` (78 строк) — `rank_jaccard`, `rank_forman`, `rank_betweenness`, `rank_effective_resistance`, `rank_ollivier_exact`, `set_gomory_hu`, `set_tarjan`, `rank_of`
- `graph_bottlenecks/curvature.py` (172 строк) — `batch_distances`, `local_distances`, `cost_matrix`, `w1_exact`, `ub_greedy`, `lb_lipschitz`, `w1_sinkhorn`, `neighbour_measures`, `ollivier_edge`
- `graph_bottlenecks/directed.py` (83 строк) — `directed_kappa`, `directed_kappa_all`, `orient`
- `graph_bottlenecks/fortify.py` (181 строк) — `candidate_pairs`, `kappa_on_edges`, `greedy_fortify`, `ghosh_boyd_fortify`, `random_fortify`, `redistribute_weights`
- `graph_bottlenecks/generators.py` (104 строк) — `planted`, `planted_sbm`, `weighted_planted`, `core_periphery_interbank`, `edge_stream`
- `graph_bottlenecks/gnn.py` (84 строк) — `cascade_rewire`, `CascadeRewire`
- `graph_bottlenecks/guard.py` (111 строк) — `guarded_greedy_fortify`
- `graph_bottlenecks/pipeline.py` (166 строк) — `CascadeConfig`, `CascadeResult`, `run_cascade`, `affected_edges`, `incremental_update`
- `graph_bottlenecks/rankers.py` (64 строк) — `jaccard`, `weighted_overlap`, `forman_augmented`, `effective_resistance_all`, `fiedler_vector`, `spectral_boundary`
- `graph_bottlenecks/selfheal.py` (142 строк) — `self_heal_loop`
- `graph_bottlenecks/signal_fortify.py` (226 строк) — `dirichlet_energy`, `edge_homophily`, `signal_rewire`, `signal_greedy_fortify`, `virtual_hub`
- `graph_bottlenecks/swarm.py` (152 строк) — `aco_fortify`, `physarum_redistribute`
- `graph_bottlenecks/unpeeling.py` (128 строк) — `kappa_labels_full`, `worst_edge`, `k_unpeel`, `k_unpeel_full_rerun`

## B.8. CANTGit package

- `cantgit/__init__.py` (16 строк)
- `cantgit/archive.py` (113 строк) — `write_colony`, `read_colony`, `state_fingerprint`
- `cantgit/cli.py` (136 строк) — `main`
- `cantgit/delta.py` (65 строк) — `create_delta`, `inspect_delta`, `apply_delta`
- `cantgit/ingest.py` (75 строк) — `add_bytes`, `add_file`, `add_multimodal`
- `cantgit/legacy.py` (79 строк) — `import_legacy_colony`, `load_any_colony`
- `cantgit/merge.py` (148 строк) — `MergeConflict`, `MergeResult`, `merge_states`, `diff_states`
- `cantgit/model.py` (188 строк) — `BlobRef`, `KnowledgeItem`, `Relation`, `ColonyState`
- `cantgit/repository.py` (378 строк) — `CANTGitError`, `CANTGitRepository`
- `cantgit/util.py` (95 строк) — `utc_now`, `json_default`, `canonical_json`, `digest_bytes`, `safe_archive_member`, `slug`, `guess_media_type`, `modality_from_media_type`, `stable_hash_feature`, `cosine`
- `examples/scripts/build_synthetic_federation.py` (85 строк) — `commit_assets`, `main`
- `examples/scripts/rollback_and_conflict_demo.py` (61 строк) — `main`
- `tests/test_cantgit.py` (223 строк) — `text_state`, `test_colony_roundtrip`, `test_archive_member_checksums_detect_tampering`, `test_add_multimodal`, `test_merge_non_overlapping_items`, `test_merge_concurrent_content_is_explicit`, `test_critical_ontology_conflict_quarantines`, `test_delta_roundtrip_and_base_gate`, `test_repository_branch_merge_log_fsck`, `test_repository_revert`, `test_repository_delta_apply`, `test_bundle_fetch_and_pull_local`, …
- `tests/test_examples.py` (18 строк) — `test_synthetic_demo_builds`

# ПРИЛОЖЕНИЕ C. ДОКУМЕНТЫ И VALIDATION-АРТЕФАКТЫ

- `CHANGELOG_V17_RU.md`
- `CHANGELOG_V18_RU.md`
- `CHANGELOG_V19_RU.md`
- `MESSAGE_TO_FELLOW_SCIENTIST_EN.md`
- `PROMPTS_V17.md`
- `README.md`
- `RELEASE_IDENTITY.json`
- `RELEASE_MANIFEST.json`
- `SHA256SUMS.txt`
- `START_HERE_RU.md`
- `VALIDATION_V17.md`
- `VALIDATION_V18.md`
- `WHEEL_SHA256.txt`
- `docs/ARCHITECTURE_V17_RU.md`
- `docs/BENCHMARKS_AND_DOD_V17.md`
- `docs/EXCLUDED_HYPOTHESES_V17.md`
- `docs/MIGRATION_V16_TO_V17.md`
- `docs/SCIENTIFIC_BOUNDARIES_V17.md`
- `profiles/diagnostic_min_v17.json`
- `profiles/sota_comprehensive_v17.json`
- `profiles/v17_ci.json`
- `provenance/inputs/IDEAS3.md`
- `provenance/inputs/IDEAS4.md`
- `provenance/inputs/SAMPLE_RESULTS_V16_AUDIT.md`
- `provenance/inputs/TZ_V17_INTEGRATED.md`
- `source/README.md`
- `source/src/benchfactory/profiles/alignment_real.json`
- `source/src/benchfactory/profiles/cantgboost_v888_cante_v11_compat.json`
- `source/src/benchfactory/profiles/ci.json`
- `source/src/benchfactory/profiles/cifar_c.json`
- `source/src/benchfactory/profiles/cifar_c_cpu.json`
- `source/src/benchfactory/profiles/continual_colony.json`
- `source/src/benchfactory/profiles/continual_colony_smoke.json`
- `source/src/benchfactory/profiles/evidence_v03.json`
- `source/src/benchfactory/profiles/evidence_v03_validation.json`
- `source/src/benchfactory/profiles/full.json`
- `source/src/benchfactory/profiles/heavy_gpu.json`
- `source/src/benchfactory/profiles/llm_small.json`
- `source/src/benchfactory/profiles/llm_strategies.json`
- `source/src/benchfactory/profiles/restoration_failure.json`
- `source/src/benchfactory/profiles/restoration_multiscale_v03.json`
- `source/src/benchfactory/profiles/smoke.json`
- `source/src/benchfactory/profiles/sota_comprehensive_v144.json`
- `source/src/benchfactory/profiles/sota_comprehensive_v15.json`
- `source/src/benchfactory/profiles/sota_comprehensive_v16.json`
- `source/src/benchfactory/profiles/sota_comprehensive_v17.json`
- `source/src/benchfactory/profiles/standard.json`
- `source/src/benchfactory/profiles/text_audio.json`
- `source/src/benchfactory/profiles/v11_ci.json`
- `source/src/benchfactory/profiles/v16_ci.json`
- `source/src/benchfactory/profiles/v17_ci.json`
- `source/src/benchfactory/profiles/vision_foundations.json`
- `source/src/cantgboost.egg-info/SOURCES.txt`
- `source/src/cantgboost.egg-info/dependency_links.txt`
- `source/src/cantgboost.egg-info/entry_points.txt`
- `source/src/cantgboost.egg-info/requires.txt`
- `source/src/cantgboost.egg-info/top_level.txt`
- `source/src/cantgboost/configs/balanced.json`
- `source/src/cantgboost/configs/minimal.json`
- `source/src/cantgboost/configs/research.json`
- `validation/FINAL_RELEASE_AUDIT.txt`
- `validation/benchfactory/doctor_v17.json`
- `validation/benchfactory/v17_ci/COLONY_SESSION.json`
- `validation/benchfactory/v17_ci/DOWNLOAD_MANIFEST.json`
- `validation/benchfactory/v17_ci/ENVIRONMENT.json`
- `validation/benchfactory/v17_ci/FINAL_INDEX.json`
- `validation/benchfactory/v17_ci/PROFILE_RESOLVED.json`
- `validation/benchfactory/v17_ci/RUN_MANIFEST.json`
- `validation/benchfactory/v17_ci/TASK_INDEX.json`
- `validation/benchfactory/v17_ci/colony_repo/.antgit/config.json`
- `validation/benchfactory/v17_ci/reports/REPORT.md`
- `validation/benchfactory/v17_ci/reports/REPORT_SUMMARY.json`
- `validation/benchfactory/v17_ci/reports/alignment_all.csv`
- `validation/benchfactory/v17_ci/reports/audio_all.csv`
- `validation/benchfactory/v17_ci/reports/common_corruptions_aggregate.csv`
- `validation/benchfactory/v17_ci/reports/common_corruptions_all.csv`
- `validation/benchfactory/v17_ci/reports/continual_colony_all.csv`
- `validation/benchfactory/v17_ci/reports/llm_all.csv`
- `validation/benchfactory/v17_ci/reports/llm_strategies_all.csv`
- `validation/benchfactory/v17_ci/reports/ood_all.csv`
- `validation/benchfactory/v17_ci/reports/restoration_all.csv`
- `validation/benchfactory/v17_ci/reports/synthetic_evidence_all.csv`
- `validation/benchfactory/v17_ci/reports/task_summary.csv`
- `validation/benchfactory/v17_ci/reports/text_all.csv`
- `validation/benchfactory/v17_ci/reports/vision_all.csv`
- `validation/benchfactory/v17_ci/reports/vision_matched_deltas.csv`
- `validation/benchfactory/v17_ci/tasks/alignment/alignment_results.csv`
- `validation/benchfactory/v17_ci/tasks/alignment/alignment_results.json`
- `validation/benchfactory/v17_ci/tasks/alignment/task_result.json`
- `validation/benchfactory/v17_ci/tasks/internal/full_flight_seed_17.json`
- `validation/benchfactory/v17_ci/tasks/internal/functional_kernel_seed_17.json`
- `validation/benchfactory/v17_ci/tasks/internal/internal_summary.json`
- `validation/benchfactory/v17_ci/tasks/internal/task_result.json`
- `validation/benchfactory/v17_ci/tasks/reconstruction_v17/reconstruction_v17_summary.json`
- `validation/benchfactory/v17_ci/tasks/reconstruction_v17/task_result.json`
- `validation/benchfactory/v17_ci/tasks/tabular_v16/tabular_metrics.csv`
- `validation/benchfactory/v17_ci/tasks/tabular_v16/tabular_summary.json`
- `validation/benchfactory/v17_ci/tasks/tabular_v16/task_result.json`
- `validation/benchmark_catalog_v17.json`
- `validation/benchmarks/sota_comprehensive_plan_v17.json`
- `validation/benchmarks/v17_benchmark_5seeds.json`
- `validation/benchmarks/v17_seed_17.json`
- `validation/benchmarks/v17_seed_18.json`
- `validation/benchmarks/v17_seed_19.json`
- `validation/benchmarks/v17_seed_20.json`
- `validation/benchmarks/v17_seed_21.json`
- `validation/performance/v17_performance.json`
- `validation/reports/V17_REPORT.md`
- `validation/reports/V17_SEED_METRICS.csv`
- `validation/reports/V18_REPORT.md`
- `validation/reports/V18_SEED_METRICS.csv`
- `validation/smoke/final_wheel_import.txt`
- `validation/smoke/wheel_seed29_console_final2.txt`
- `validation/smoke/wheel_seed29_final2.json`
- `validation/smoke/wheel_smoke.txt`
- `validation/tests/pytest_release_source_156.txt`
- `validation/tests/pytest_release_source_238.txt`
- `validation/tests/pytest_release_wheel_156.txt`
- `validation/tests/pytest_release_wheel_238.txt`
- `validation/tests/pytest_v17_collect.txt`
- `validation/tests/pytest_v17_source.txt`
- `validation/tests/pytest_v17_wheel.txt`
- `validation/tests/pytest_v19_source.txt`
- `validation/tests/pytest_v19_wheel.txt`

## C.2. CANTGit documents

- `.pytest_cache/README.md`
- `CHANGELOG.md`
- `CITATION.cff`
- `HUGGINGFACE_UPLOAD.md`
- `LICENSE.txt`
- `MANIFEST.json`
- `README.md`
- `README_HUGGINGFACE.md`
- `README_RU.md`
- `SHA256SUMS.txt`
- `START_HERE_RU.md`
- `VALIDATION.md`
- `conflict-demo-output/.cantgit/config.json`
- `conflict-demo-output/CONFLICT_ROLLBACK_RESULT.json`
- `demo-output/DEMO_RESULT.json`
- `demo-output/world/.cantgit/config.json`
- `docs/ARCHITECTURE_RU.md`
- `docs/FORMAT_SPEC.md`
- `docs/MERGE_SAFETY_CONTRACT.md`
- `docs/MIGRATION_FROM_ANTGIT_V0_2.md`
- `docs/ROADMAP.md`
- `examples/COMMANDS.md`
- `examples/assets/art.txt`
- `examples/assets/caption.txt`
- `examples/assets/medicine.txt`
- `examples/assets/pulse_video.json`
- `provenance/UPSTREAM.md`
- `validation/VALIDATION_SUMMARY.json`
- `validation/ant_help.txt`
- `validation/ant_help_final.txt`
- `validation/clean_install.txt`
- `validation/clean_install_final.txt`
- `validation/conflict_demo_stdout.json`
- `validation/conflict_final_stdout.json`
- `validation/demo_final_stdout.json`
- `validation/demo_stdout.json`
- `validation/internal_checksum_verify.txt`
- `validation/pytest.txt`
- `validation/pytest_final.txt`
- `validation/wheel_add.json`
- `validation/wheel_add_final.json`
- `validation/wheel_build.txt`
- `validation/wheel_build_final.txt`
- `validation/wheel_commit.json`
- `validation/wheel_commit_final.json`
- `validation/wheel_fsck.json`
- `validation/wheel_fsck_final.json`
- `validation/wheel_import_final.txt`
- `validation/wheel_init.json`
- `validation/wheel_init_final.json`


# ПРИЛОЖЕНИЕ D. RELEASE IDENTITY SUMMARY

```text
CANTGBoost version: 19.0.0
Status: RELEASED
Python: >=3.11
Source tests: 309 passed, 0 failed
Wheel tests: 309 passed, 0 failed
Known warnings: 7
v19 gate: PASS
Significant gain tests: bunker, restricted, rollback, grounding, attestation, codiscovery
Boldness Ledger acceptance: PASS
Overhead budget: <=15%, median used as gating statistic
CANTGit version: 0.3.0
CANTGit tests: 18 passed
```

# ПРИЛОЖЕНИЕ E. РЕКОМЕНДУЕМАЯ ФОРМУЛИРОВКА ДЛЯ ZENODO DESCRIPTION

SVE Engine / CANTGBoost v19.0 is an evidence-gated research architecture combining finite-dimensional functional–ontological modeling, local canonical geometry, selective prediction, conformal risk control, extreme-tail diagnostics, hysteretic emergency modes, provenance-aware ledgers, complex phase grounding, dynamic Shapley attribution, and co-discovery accounting. The release preserves negative results and scientific boundaries: real-LLM grounding, production adversarial validation, scalable co-discovery indexing, formal privacy, and weight-level rollback remain open. The archive also includes CANTGit v0.3, a content-addressed Git-like prototype for versioning ontology branches, `.antcolony` snapshots, `.deltacolony` semantic changes, explicit conflicts, quarantine, and rollback.

# ПРИЛОЖЕНИЕ F. CITATION NOTE

Рекомендуемая цитата:

```text
Kovnatsky, A. (2026). SVE Engine / CANTGBoost v19.0:
Map of Scientific-Architectural Ideas, Hypotheses and Solutions.
Zenodo Prior Art Preprint.
```

После публикации следует заменить эту заглушку на DOI и зафиксировать exact archive SHA-256.

---

**Конец карты Prior Art.**


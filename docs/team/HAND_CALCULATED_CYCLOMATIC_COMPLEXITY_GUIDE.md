# Hand-calculated booking complexity

## Start with a small example

Draw four boxes for entry, an `if` condition, an action, and a shared exit. Draw entry → condition, true → action, action → exit, and false → exit. With four nodes, four directed edges and one connected component, the calculation is `4 − 4 + 2 = 2`. Count one independent choice plus the initial path. If a return exists on each side, draw both returns and join them to the same exit. Splitting a straight-line box adds one node and one edge and leaves the result unchanged.

## Draw MediHub by hand

Open [book_appointment, lines 213–339](../../backend/routes/patient.py#L213) beside the [source-linked numbered graph](../../tests/team/evidence/phase2/closure/booking-cfg.md). The graph contains all node labels and all 91 numbered edge labels. Draw its intake/validation, time-and-capacity, and persistence sections on three areas of the page. Keep a single return sink. Number the entry 1 and exit 2. The historical graph enumerates the other nodes backwards from the last return, so trace edges forward rather than assuming numbering is execution order.

1. Start at node 1. Follow the patient lookup, profile/blacklist guards, JSON-object check and required-field guards. Each reject return leads to node 2.
2. Draw doctor ID coercion and its handler, then domain bounds and doctor lookup. Draw the date parse and its handler, then the past-date rejection.
3. Draw the start-time type and parse guards, notes validation, hour-band branches and the nested same-day cutoff. At the evening branch, trace the incoming false edge from the morning check. Both successful bands lead toward the date/cutoff decision.
4. Draw availability, doctor conflict, patient conflict and commit branches. Every failure and the successful response join node 2. A handled-exception path is counted once per local handler. Framework decorators and uncaught runtime failures are outside this graph convention.
5. Tick each edge once in the complete graph. Count `N = 69`, `E = 91`, `P = 1`. The hand result is **91 − 69 + 2 = 24**. Count every extra successor to cross-check the result. There are **23** nodes with two successors, including 20 explicit condition checks and three abstracted handled-exception dispatches. The other nodes are 45 single successors and one sink. The tally gives `23×2 + 45 = 91`, and `1 + 23 = 24`.

## Explain the differences in the viva

- Under the statement-level convention, a compound predicate is one decision. Expand only the explicit Boolean `and` and `or` operands. The string-ID check adds two choices, and the integer/range, active doctor and notes checks add one each. Leave chained comparisons intact under this convention. This gives five more nodes and ten more edges, so `101 − 74 + 2 = 29`.
- Expand the inline range-prefix conditional at line 269 as a separate choice to reach 30. Radon 6.0.1 measures the function at **30** using its Python AST rules. The adjusted result matches Radon under the illustrated convention.
- The native SonarQube Community Build 26.11.0.134175 artifact from run **46142125432** reports **82** for the entire patient route file, including its other functions. The analyzed merge revision is `e6421e82096a12ea54cb3d96163a94aa23251b02`. The supported measures endpoint returns the `FIL` component. Sonar calculates per-function complexity internally and aggregates those scores. The Server documentation describes the function-score visibility limitation, and the Community Build artifact and measures API provide no verified numeric measure for this Python function. A function-level rule issue identifies a code location. [Community Build metrics](https://docs.sonarsource.com/sonarqube-community-build/user-guide/code-metrics/metrics-definition#cyclomatic-complexity) · [Supported measures API](https://docs.sonarsource.com/sonarqube-community-build/extension-guide/web-api) · [SonarQube Server visibility limitation](https://docs.sonarsource.com/sonarqube-server/2026.1/user-guide/code-metrics/metrics-definition#cyclomatic-complexity)

[Full Mermaid SVG, source verification and scan archive](../../tests/team/evidence/phase2/cfg/README.md) · [Earlier independent edge verification](../../tests/team/evidence/final-reconstruction/cfg-verification.json) · [Saved Radon output](../../tests/team/evidence/phase2/independent-closure/radon-patient.json)

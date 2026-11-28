# Final repository and File Explorer inventory

This is a read-only snapshot taken on 28 November 2026 before the layout corrections and inventory documents were applied. The scanned branch was `final-audit-corrections` at `046eb030581b2f85f8a8757616a16006140c00bd`, with `origin/main` at `50554b9aefbf514bc4998aed1bedd20441f793f3`. The assignment source was the locally held seven-page `docs/team/_codex_inputs/SQE_Final_Project Fall 2026(6).pdf`, including the 120-mark rubric and the §6 requirement to preserve `.git`. [PR #19](https://github.com/i243086-dotcom/Medihub-SQE/pull/19)

## What was counted

- **10,763 local files outside `.git`**, 358.88 MiB of logical bytes. These include 1,039 tracked files, 9,723 ignored paths and one untracked file at the start.
- **1,291 project files and evidence paths** after excluding installed dependencies, caches and local reference/development data. This figure includes 252 ignored evidence paths, mostly local coverage artifacts.
- **991 tracked paths in main**. The correction branch had 48 tracked paths absent from main and 67 tracked paths added or changed compared with main.
- **88 Markdown files**, including 62 outside the venv and 26 installed with dependencies. The six new audit files are outside these snapshot counts, including four new Markdown documents.
- **`.git/`** was present as a hidden folder. It held 1,627 files and 30.73 MiB. Only file metadata was counted in this directory. Git history, references, tags, reflogs and metadata have a different purpose from the project files and are excluded from the tables below. Git may repack objects, so this size is a point-in-time measure.
- File sizes are logical bytes converted to MiB, rather than NTFS allocated bytes. No filesystem read errors were reported during the inventory. `AUDIT_PHASE1_TO_5.md` was the only pre-existing untracked project file. No cleanup was performed.

[Path-by-path CSV outside `.git` and the venv](FINAL_FILE_INVENTORY.csv) · [Every Markdown file, including venv Markdown](FINAL_MARKDOWN_INVENTORY.md) · [Proposed cleanup, not executed](PROPOSED_SUBMISSION_CLEANUP.md) · [Submission mapping](SUBMISSION_CHECKLIST.md)

## File Explorer tree

```text
Medihub/
├── .git/                      Git history, refs, tag and configuration
├── .github/workflows/         Required pull request gates and gated loopback preview
├── .pytest_cache/             Local pytest cache
├── .scannerwork/              Local Sonar scanner working data
├── .venv/                     Installed Windows Python environment
├── backend/                   Flask and workflows, models, seeder, migrations
│   └── instance/              Ignored development database and local data
├── frontend/                  Integrated Vue interface and browser assets
├── docs/
│   └── team/
│       ├── progress/          Dated project checkpoints
│       ├── ai_prompts/        Original available prompts for AI disclosure
│       └── _codex_inputs/     Ignored source assignment, review inputs and diagnostics
├── screenshots/               Original upstream screenshots
├── tests/
│   └── team/
│       ├── unit/, api/, e2e/   Functional and browser tests
│       ├── phase3/, phase4/, phase5/
│       ├── data/, tools/      Specs, fixtures, generator and runners
│       └── evidence/          Phase 1–5 results and final audit evidence
└── Root files                README, requirements, CI configuration and local audit
```

## Major sizes

| Area | Files | Logical size | Tracked | Ignored | Untracked |
|---|---:|---:|---:|---:|---:|
| `.github` | 1 | 0.01 MiB | 1 | 0 | 0 |
| `.pytest_cache` | 5 | 0.08 MiB | 0 | 5 | 0 |
| `.scannerwork` | 2 | 0.00 MiB | 0 | 2 | 0 |
| `.venv` | 9,142 | 251.20 MiB | 0 | 9,142 | 0 |
| `Root files` | 10 | 0.19 MiB | 7 | 2 | 1 |
| `backend` | 44 | 0.26 MiB | 25 | 19 | 0 |
| `docs` | 300 | 16.50 MiB | 29 | 271 | 0 |
| `frontend` | 8 | 0.26 MiB | 8 | 0 | 0 |
| `screenshots` | 6 | 1.10 MiB | 6 | 0 | 0 |
| `tests` | 1,245 | 89.27 MiB | 963 | 282 | 0 |

## Work areas and evidence sizes

| Area | Files | Logical size | Tracked | Ignored | Untracked |
|---|---:|---:|---:|---:|---:|
| `docs/team/_codex_inputs` | 271 | 15.02 MiB | 0 | 271 | 0 |
| `docs/team/ai_prompts` | 2 | 0.04 MiB | 2 | 0 | 0 |
| `docs/team/progress` | 2 | 0.02 MiB | 2 | 0 | 0 |
| `tests/team/__pycache__` | 4 | 0.02 MiB | 0 | 4 | 0 |
| `tests/team/api` | 15 | 0.16 MiB | 8 | 7 | 0 |
| `tests/team/data` | 6 | 0.81 MiB | 6 | 0 | 0 |
| `tests/team/e2e` | 3 | 0.05 MiB | 2 | 1 | 0 |
| `tests/team/evidence` | 1 | 0.00 MiB | 1 | 0 | 0 |
| `tests/team/evidence/final-audit` | 7 | 0.45 MiB | 7 | 0 | 0 |
| `tests/team/evidence/final-reconstruction` | 22 | 1.88 MiB | 22 | 0 | 0 |
| `tests/team/evidence/phase1` | 7 | 0.19 MiB | 7 | 0 | 0 |
| `tests/team/evidence/phase2` | 854 | 44.76 MiB | 591 | 263 | 0 |
| `tests/team/evidence/phase3` | 121 | 16.47 MiB | 121 | 0 | 0 |
| `tests/team/evidence/phase4` | 94 | 1.96 MiB | 94 | 0 | 0 |
| `tests/team/evidence/phase5` | 65 | 21.80 MiB | 65 | 0 | 0 |
| `tests/team/phase3` | 3 | 0.01 MiB | 3 | 0 | 0 |
| `tests/team/phase4` | 1 | 0.01 MiB | 1 | 0 | 0 |
| `tests/team/phase5` | 7 | 0.03 MiB | 5 | 2 | 0 |
| `tests/team/tools` | 20 | 0.14 MiB | 19 | 1 | 0 |
| `tests/team/unit` | 9 | 0.22 MiB | 5 | 4 | 0 |

## File categories

| Area | Files | Logical size | Tracked | Ignored | Untracked |
|---|---:|---:|---:|---:|---:|
| `Application` | 33 | 0.36 MiB | 33 | 0 | 0 |
| `CI and analysis configuration` | 3 | 0.01 MiB | 3 | 0 | 0 |
| `Documentation and prompts` | 30 | 1.50 MiB | 30 | 0 | 0 |
| `Evidence and evidence documentation` | 1,160 | 86.43 MiB | 908 | 252 | 0 |
| `Local references or development data` | 268 | 14.60 MiB | 0 | 267 | 1 |
| `Regenerable local output/dependencies` | 9,204 | 253.52 MiB | 0 | 9,204 | 0 |
| `Root packaging/configuration` | 4 | 0.00 MiB | 4 | 0 | 0 |
| `Tests, runners and fixture definitions` | 55 | 1.36 MiB | 55 | 0 | 0 |
| `Upstream presentation images` | 6 | 1.10 MiB | 6 | 0 | 0 |

## Folder purpose and packaging recommendation

| Folder | Content and phases | Run / reproduce / prove | ZIP recommendation |
|---|---|---|---|
| `.git/` | Local repository metadata, refs and commit history. The original baseline tag dereferences to `e58ce855f5fb0c725ece13fa0a44d25486078465`. | Git preservation and viva history. | Include hidden `.git` intact. Review local Git configuration for accidental credentials without modifying history. |
| `.github/` | `workflows/phase2-quality.yml` orchestrates required checks, analysis settings and the gated loopback job. | Required to reproduce GitHub CI. Original workflow history supports blocked/fixed gates. | Keep paths and tracked configuration. |
| `backend/` | Flask factory/configuration, routes, models, SQLite dependencies, seeding and migrations. | Required for app and all test levels. | Include tracked source and migrations. Leave ignored `instance/` data and bytecode local. |
| `frontend/` | Original HTML, JavaScript and CSS with the verified accessibility correction. | Required for browser workflows and the authentic Phase 3 baseline comparison. | Include tracked content. |
| `docs/` | Architecture, historical service notes and `setup.md`. | The Windows section of `setup.md` is required to reproduce the demo. Historical Redis and logging notes explain upstream scope. | Keep all tracked docs. Use the current Windows steps first. |
| `docs/team/` | Specification, report, test plan, coverage scope, use cases, risks, status and packaging. | Primary academic and evidence navigation. | Include tracked documentation and the editable Word source. |
| `docs/team/progress/` | Dated audits and runtime/Stage D checkpoints. | Establish historical decisions and discovery sequence. | Keep supporting history. |
| `docs/team/ai_prompts/` | Available original master and Phase 2 instructions. | Supports the AI-use record and viva provenance. | Keep tracked original prompts. |
| `docs/team/_codex_inputs/` | Ignored assignment PDF, supplied guides, Word backups and local diagnostics. | Assignment authority and history. The runnable project and submitted evidence do not require the local backups. | Keep locally. The historical Phase 2 checklist links a local copy of the PDF that a clean clone will not contain. |
| `tests/` and `tests/team/` | Team conftest, unit/API/browser suites, runner configuration and phase tests. | Required to reproduce actual project testing, separate from upstream code. | Include tracked source and relative paths. |
| `tests/team/unit/` | Rule, boundary, transition, MCC/MC/DC and constraint coverage tests. | Reproduces selected white-box evidence. | Keep. |
| `tests/team/api/` | Real endpoint, generated cases, lifecycle, authorization and concurrent race checks. | Reproduces assertions and database postconditions. | Keep. |
| `tests/team/e2e/` | Playwright use-case flows and Chromium fixture integration. | Executes 30 flows; ties screenshots/JUnit to actual assertions. | Keep. |
| `tests/team/phase3/` | Usability and keyboard checks plus accessibility tooling input. | Reproduces authenticated booking/cancellation audits with the matching application revision. | Keep and retain pinned browser assets instructions. |
| `tests/team/phase4/` | Defensive access and result readback tests. | Reproduces normal patient/doctor actions against isolated data. | Keep along with the passive-runner script. |
| `tests/team/phase5/` | k6 operation, runner setup and controlled recovery test. | Reproduces load and recovery design. Hardware-specific results retain the original Windows environment. | Keep. |
| `tests/team/tools/` | Generation, analysis, mutation, defensive passive collection, gate and report helpers. | Required by CI or replay commands. The original tool reports remain primary. | Keep. |
| `tests/team/data/` | OpenAPI specifications, generated data, and proposals. | Required by generated API and verification tests. | Keep inputs and generated fixtures that tests consume. |
| `tests/team/evidence/` | Native artifacts, derived verification, captured screenshots, commands, issue data and historical records. | Some datasets prove outcomes or let reviewers compare separate revisions. Runnable reports may need adjacent assets. | Keep all tracked material and original history. Review ignored diagnostics individually before packaging. |
| `screenshots/` | Upstream README images. The assessed screenshots live under phase evidence. | Supports upstream README presentation. | Keep as tracked supporting files. |
| `.venv/`, `.pytest_cache/`, `.scannerwork/`, bytecode, root `.coverage` and `debug.log` | Installed dependencies, caches, temporary analysis or log output. | Recreated by dependency installation or tool execution. | Local or generated. Omit from a future submission copy after checking no canonical report depends on an ignored file. |
| External tools | Installed outside the repository, including Python launcher, GitHub CLI and native k6. Word renders the DOCX. Tool-specific installers, browser/asset caches, Docker data, ZAP and Sonar working directories do not belong in the project tree. | Saved version/reproducibility records accompany the relevant phase. | Keep version and commands. Leave installed binaries, caches and installers outside the ZIP. |

[Recorded Windows versions and executable locations](../../tests/team/evidence/final-reconstruction/windows-tools.json) · [Native k6 installation](../../tests/team/evidence/phase5/k6-installation.json)

## Evidence groups and Word coverage

| Group | Generator and provenance | Word claim and location | Retain |
|---|---|---|---|
| [Phase 1](../../tests/team/evidence/phase1/) | Original browser PNGs, edge-safe seed/reset output, Git baseline, API and database readback. | §9 local baseline behavior and isolation. | Original files and timestamps. |
| [Phase 2 native and technical index](PHASE2_FINAL_TECHNICAL_AUDIT.md) | pytest JUnit/terminal, coverage.py XML/HTML/JSON, GitHub Actions and Sonar exports. Scope cross-checks and per-input coverage ledgers are derived. | §§13–17 exact test evidence, 100% chosen scope and broader-backend limitations. | Keep source output and derived ledgers, with report assets kept adjacent. |
| [Phase 2 MCC and MC/DC](../../tests/team/evidence/final-audit/README.md) | Full combinations and observed independent pairs joined against assertions and native pytest. Archived variants retain historical revisions. | §14.2 business decision and guard scope. | Full tables, tests, JUnit and history. |
| [EP/BVA and OpenAPI](../../tests/team/evidence/final-reconstruction/README.md) | Spec, consumed data, proposed regeneration, native API JUnit and SQLite-related outcomes with derived matrix. | §14.3 boundaries, proposed policy and actual API behavior. | Input YAML, generated JSON, implementation, native tests and per-input mapping. |
| [Use cases](PHASE2_USE_CASES.md) and [mutation evidence](../../tests/team/evidence/phase2/independent-closure/final-ci/mutation/) | Native Chromium/pytest output and screenshots, Cosmic Ray output and separate custom mutation results. | §§14.4–14.5 flows and postconditions, score, survivors and quality gates. | Keep dated reports and before/fix-after output. |
| [GitHub Actions gate](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45662563964) and [fix verification](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45663975402) | Native run and job histories. CI outputs may expire, so committed excerpts retain provenance. | §§14.5, 17 and 22 blocked/fixed pipeline and latest applicable evidence. | Keep archived logs, exports, exact links and workflow. |
| [Phase 3 native](../../tests/team/evidence/phase3/native/README.md) | Official Lighthouse before/after HTML and JSON, full axe-core JSON, pytest/JUnit and original PNGs. Historical custom or secondary reports are labeled. | §18 comparison, keyboard control and figures, §21.1 item-level links. | Include originals, tool settings and report assets. |
| [Phase 4 native](../../tests/team/evidence/phase4/native/README.md) | Official ZAP passive HTML/JSON, native pip-audit JSON and console, package list and role pytest artifacts. Historical summaries and linked assets remain. | §19 passive and dependency observations and controls, §21.1 finding links. | Keep native export folder intact, including stylesheet license and image assets. |
| [Phase 5 native](../../tests/team/evidence/phase5/README.md) | k6 raw streams, dashboards, console, thresholds recorded before testing, pytest/JUnit and SQLite checkpoints. Derived statistics separate the matched and historical series. | §20 performance and rollback/retry, §21.1 verified checkpoints. | Keep the four native runs, interrupted historical attempts, recovery and environment evidence. |
| [Final reconstruction evidence](../../tests/team/evidence/final-reconstruction/README.md) | Latest retained tool-native XML/JSON and separate interpretation matrices, tool commands and layout verifications. | §§13–17 and 21–22. | Keep the cross-phase navigation and original outputs. |

## Duplication and conflicting interpretations

The hash scan found **87 exact-content groups** among nonempty tracked files. Similarity screening compared Markdown headings and word sets; a high match alone gives no permission to remove a file. [Duplicate path list and exact-link notes](FINAL_REPOSITORY_INVENTORY.md#largest-tracked-files)

| Group | Repeated versus unique | Dependencies and canonical choice |
|---|---|---|
| Three `booking-cfg.md` files | Closure and final-candidate are byte-identical. The earlier verification graph differs in notation and paths. | The CFG guide and `phase2/cfg/README.md` are current. The closure definition is the source of the rendered full SVG. Retain the old paths as historical evidence. |
| Phase 3 `before/findings.md` and `findings.md` | Selectors and interpretations strongly overlap. The baseline has baseline statuses; the later file records remediation, added cancellation evidence and historical supplementary risk context. | Use `phase3/native/README.md` for original audited results and Word §21.1 for final mappings. Preserve both historical perspectives. |
| Original vs native screenshot folders and Phase 2 captured browser runs | Repeatable states can yield identical pixels. Identical PNG bytes do not prove that run IDs, fixtures, or timestamps match. | The respective pytest HTML files reference screenshot paths. Keep the file alongside each report. |
| Repeated coverage and mutation folders | Some exports or CSS/JS support files are identical. Cases, revisions, scope and report packaging differ across runs. | Canonical current interpretation is the Phase 2 technical audit. Earlier run folders prove blocked/fixed and historical behavior. Keep native report trees intact. |
| Early Phase 2 risk and effort documentation | Early Sonar and effort descriptions conflict with final states because they were written before subsequent verifications. | Use the final rubric audit, schedule and Word §§11–12, 16 and 22 for submission. Preserve early material as dated history. |
| k6 initial and matched series | Same operation and test design. Native times, requests and exit/status differ. | `phase5/results.md` is the interpretation of the matched series. Initial-series logs retain interrupted attempts. |
| Word and Markdown technical sections | The same headline counts appear in both. Markdown contains test IDs, commands, data and exact artifact references beyond the report summary. | Keep both. Use the Word report for the academic narrative, and the phase evidence indexes for replay and viva. |

## Largest tracked files

| File | Logical size |
|---|---:|
| `tests/team/evidence/phase5/runs/P5-L03/metrics.jsonl` | 7.13 MiB |
| `tests/team/evidence/phase5/runs/P5-L04/metrics.jsonl` | 6.93 MiB |
| `tests/team/evidence/phase2/independent-closure/final-ci/browser/browser.html` | 2.19 MiB |
| `tests/team/evidence/phase2/closure/final-ci/browser/browser.html` | 2.19 MiB |
| `tests/team/evidence/phase2/closure/verified/browser/browser.html` | 2.19 MiB |
| `tests/team/evidence/phase2/final-candidate/final/suite/pytest.html` | 2.07 MiB |
| `tests/team/evidence/phase5/runs/P5-L01/metrics.jsonl` | 1.51 MiB |
| `tests/team/evidence/phase5/runs/P5-L02/metrics.jsonl` | 1.49 MiB |
| `tests/team/evidence/phase5/initial-series/P5-L01/metrics.jsonl` | 1.49 MiB |
| `tests/team/evidence/phase5/initial-series/P5-L02/metrics.jsonl` | 1.48 MiB |
| `docs/team/MediHub_SQE_Continuous_Report_Verified.docx` | 1.17 MiB |
| `tests/team/evidence/phase3/native/before/pytest.html` | 1.02 MiB |
| `tests/team/evidence/phase3/native/after/pytest.html` | 1.02 MiB |
| `tests/team/evidence/phase2/independent-closure/final-ci/mutation/cosmic-dump.jsonl` | 0.91 MiB |

[Exact duplicate groups](FINAL_REPOSITORY_INVENTORY.md#exact-duplicate-groups)

## Exact duplicate groups

Groups contain nonempty tracked files with identical SHA-256 and byte length. Their different paths can carry provenance or support an HTML report. The table is an audit finding only.

1. 248,586 B · `tests/team/evidence/phase4/native/screenshots/P4-06.png` · `tests/team/evidence/phase4/screenshots/P4-06.png`
2. 144,836 B · `tests/team/evidence/phase2/final-candidate/sonar-final/issues.json` · `tests/team/evidence/phase2/final-candidate/sonar/issues.json`
3. 75,011 B · `tests/team/evidence/phase3/native/screenshots/after/booking-audited.png` · `tests/team/evidence/phase3/screenshots/after/booking-audited.png`
4. 73,477 B · `tests/team/evidence/phase3/native/screenshots/before/booking-audited.png` · `tests/team/evidence/phase3/screenshots/before/booking-audited.png`
5. 61,568 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e1/test-finished-1.png`
6. 61,516 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e1/test-finished-1.png`
7. 61,484 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a1/test-finished-1.png`
8. 61,471 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-a2/test-finished-1.png`
9. 61,436 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-e2/test-finished-1.png`
10. 59,344 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a1/test-finished-1.png`
11. 59,055 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a1/test-finished-1.png`
12. 58,908 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-n/test-finished-1.png`
13. 57,407 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-a2/test-finished-1.png`
14. 55,409 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-n/test-finished-1.png`
15. 55,389 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e2/test-finished-1.png`
16. 54,544 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e2/test-finished-1.png`
17. 53,184 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-n/test-finished-1.png`
18. 52,374 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc01-discover-doctor-chromium-uc01-e1/test-finished-1.png`
19. 52,083 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-n/test-finished-1.png`
20. 52,047 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e2/test-finished-1.png`
21. 51,940 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a2/test-finished-1.png`
22. 51,883 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-e1/test-finished-1.png`
23. 51,478 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-a1/test-finished-1.png`
24. 50,939 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-n/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-n/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-n/test-finished-1.png`
25. 50,167 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a2/test-finished-1.png`
26. 48,787 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e1/test-finished-1.png`
27. 48,600 B · `tests/team/evidence/phase3/native/screenshots/after/lighthouse-cancellation.png` · `tests/team/evidence/phase3/native/screenshots/before/lighthouse-cancellation.png`
28. 47,932 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e1/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e1/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e2/test-finished-1.png`
29. 44,713 B · `tests/team/evidence/phase4/native/screenshots/P4-01.png` · `tests/team/evidence/phase4/screenshots/P4-01.png`
30. 44,680 B · `tests/team/evidence/phase3/native/screenshots/after/booking-keyboard-focus.png` · `tests/team/evidence/phase3/screenshots/after/booking-keyboard-focus.png`
31. 44,455 B · `tests/team/evidence/phase3/findings.json` · `tests/team/evidence/phase3/native/findings.json`
32. 43,549 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc02-schedule-date-chromium-uc02-n/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-e1/test-finished-1.png`
33. 43,358 B · `tests/team/evidence/phase3/native/screenshots/after/booking-rejection.png` · `tests/team/evidence/phase3/screenshots/after/booking-rejection.png`
34. 42,931 B · `tests/team/evidence/phase4/native/screenshots/P4-05.png` · `tests/team/evidence/phase4/screenshots/P4-05.png`
35. 42,921 B · `tests/team/evidence/phase3/screenshots/after/cancellation-audited.png` · `tests/team/evidence/phase3/screenshots/before/cancellation-audited.png`
36. 42,761 B · `tests/team/evidence/phase3/native/screenshots/before/booking-keyboard-focus.png` · `tests/team/evidence/phase3/screenshots/before/booking-keyboard-focus.png`
37. 41,353 B · `tests/team/evidence/phase2/phase1_reaudit/run-02/current-booking.png` · `tests/team/evidence/phase2/phase1_reaudit/run-03/baseline-booking.png`
38. 41,184 B · `tests/team/evidence/phase4/native/screenshots/P4-03.png` · `tests/team/evidence/phase4/screenshots/P4-03.png`
39. 40,771 B · `tests/team/evidence/phase3/native/screenshots/before/booking-rejection.png` · `tests/team/evidence/phase3/screenshots/before/booking-rejection.png`
40. 40,209 B · `tests/team/evidence/phase3/native/screenshots/after/booking-specialty-focus.png` · `tests/team/evidence/phase3/screenshots/after/booking-specialty-focus.png`
41. 39,914 B · `tests/team/evidence/phase2/phase1_reaudit/run-03/baseline-doctor.png` · `tests/team/evidence/phase2/phase1_reaudit/run-03/current-doctor.png`
42. 39,698 B · `tests/team/evidence/phase2/phase1_reaudit/run-02/baseline-cancellation.png` · `tests/team/evidence/phase2/phase1_reaudit/run-02/current-cancellation.png`
43. 39,141 B · `tests/team/evidence/phase4/native/screenshots/P4-07.png` · `tests/team/evidence/phase4/screenshots/P4-07.png`
44. 38,731 B · `tests/team/evidence/phase4/native/screenshots/P4-04.png` · `tests/team/evidence/phase4/screenshots/P4-04.png`
45. 38,437 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-n/test-finished-1.png` · `tests/team/evidence/phase3/screenshots/after/cancellation-success.png` · `tests/team/evidence/phase3/screenshots/before/cancellation-success.png`
46. 38,052 B · `tests/team/evidence/phase3/native/screenshots/after/cancellation-success.png` · `tests/team/evidence/phase3/native/screenshots/before/cancellation-success.png`
47. 37,991 B · `tests/team/evidence/phase3/native/screenshots/after/booking-success.png` · `tests/team/evidence/phase3/screenshots/after/booking-success.png`
48. 37,735 B · `tests/team/evidence/phase2/closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a2/test-finished-1.png` · `tests/team/evidence/phase2/closure/verified/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a2/test-finished-1.png` · `tests/team/evidence/phase2/independent-closure/final-ci/browser/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-a2/test-finished-1.png`
49. 36,771 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-e2/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc06-doctor-readback-chromium-uc06-n/test-finished-1.png`
50. 36,742 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a1/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-a2/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc03-submit-booking-chromium-uc03-n/test-finished-1.png`
51. 36,738 B · `tests/team/evidence/phase3/native/screenshots/before/booking-success.png` · `tests/team/evidence/phase3/screenshots/before/booking-success.png`
52. 35,903 B · `tests/team/evidence/phase4/native/screenshots/P4-02.png` · `tests/team/evidence/phase4/screenshots/P4-02.png`
53. 35,470 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a1/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc05-cancel-appointment-chromium-uc05-a2/test-finished-1.png`
54. 34,891 B · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e1/test-finished-1.png` · `tests/team/evidence/phase2/final-candidate/final/suite/screenshots/tests-team-e2e-test-appointment-flows-py-test-uc04-patient-appointment-list-chromium-uc04-e2/test-finished-1.png`
55. 32,401 B · `tests/team/evidence/phase3/native/screenshots/after/cancellation-audited.png` · `tests/team/evidence/phase3/native/screenshots/before/cancellation-audited.png`
56. 27,212 B · `tests/team/evidence/phase3/native/screenshots/before/cancellation-active.png` · `tests/team/evidence/phase3/screenshots/after/cancellation-active.png` · `tests/team/evidence/phase3/screenshots/before/cancellation-active.png`
57. 27,188 B · `tests/team/evidence/phase2/closure/final-ci/unit/htmlcov/coverage_html_cb_54cfdca1.js` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/htmlcov/coverage_html_cb_54cfdca1.js`
58. 16,131 B · `tests/team/evidence/phase2/closure/final-ci/unit/htmlcov/style_cb_4667309f.css` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/htmlcov/style_cb_4667309f.css`
59. 13,079 B · `tests/team/evidence/phase2/closure/mutation-survivor-review.csv` · `tests/team/evidence/phase2/final-candidate/mutation-survivor-review.csv` · `tests/team/evidence/phase2/independent-closure/mutation-survivor-review.csv` · `tests/team/evidence/phase2/verification/mutation-survivor-review.csv`
60. 13,035 B · `tests/team/evidence/phase4/native/zap-config.json` · `tests/team/evidence/phase4/zap-config.json`
61. 10,531 B · `tests/team/evidence/phase2/closure/final-ci/unit/br02-mcc.csv` · `tests/team/evidence/phase2/closure/verified/unit/br02-mcc.csv` · `tests/team/evidence/phase2/final-candidate/final/br02-mcc.csv` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/br02-mcc.csv` · `tests/team/evidence/phase2/verification/br02-mcc.csv` · `tests/team/evidence/phase2/verification/final/br02-mcc.csv` · `tests/team/evidence/phase2/verification/release/br02-mcc.csv`
62. 9,004 B · `tests/team/evidence/phase2/closure/final-ci/unit/htmlcov/keybd_closed_cb_900cfef5.png` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/htmlcov/keybd_closed_cb_900cfef5.png`
63. 7,480 B · `tests/team/evidence/phase2/closure/booking-cfg.md` · `tests/team/evidence/phase2/final-candidate/booking-cfg.md`
64. 4,861 B · `tests/team/evidence/phase2/verification/release/unit/scoped-check.json` · `tests/team/evidence/phase2/verification/release/unit/scoped.json`
65. 4,861 B · `tests/team/evidence/phase2/verification/final/suite/scoped.json` · `tests/team/evidence/phase2/verification/release/suite/scoped.json`
66. 3,710 B · `tests/team/evidence/phase2/closure/sonar-final/s4502.json` · `tests/team/evidence/phase2/closure/sonar-s4502.json`
67. 3,187 B · `tests/team/evidence/phase2/final-candidate/sonar-final/measures.json` · `tests/team/evidence/phase2/final-candidate/sonar/measures.json`
68. 1,938 B · `tests/team/evidence/phase2/final-candidate/sonar-final/native-gate.json` · `tests/team/evidence/phase2/final-candidate/sonar/native-gate.json`
69. 1,732 B · `tests/team/evidence/phase2/closure/final-ci/unit/htmlcov/favicon_32_cb_c827f16f.png` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/htmlcov/favicon_32_cb_c827f16f.png`
70. 870 B · `tests/team/evidence/phase4/P4-07.json` · `tests/team/evidence/phase4/native/P4-07.json`
71. 657 B · `tests/team/evidence/phase4/P4-05.json` · `tests/team/evidence/phase4/native/P4-05.json`
72. 653 B · `tests/team/evidence/phase4/P4-04.json` · `tests/team/evidence/phase4/native/P4-04.json`
73. 649 B · `tests/team/evidence/phase4/P4-03.json` · `tests/team/evidence/phase4/native/P4-03.json`
74. 611 B · `tests/team/evidence/phase2/closure/mutation-ci-exact/effective-cosmic.toml` · `tests/team/evidence/phase2/final-candidate/mutation-ci-exact/effective-cosmic.toml` · `tests/team/evidence/phase2/independent-closure/ci/mutation/effective-cosmic.toml` · `tests/team/evidence/phase2/independent-closure/final-ci/mutation/effective-cosmic.toml`
75. 509 B · `tests/team/evidence/phase2/verification/mutation-after/effective-cosmic.toml` · `tests/team/evidence/phase2/verification/mutation-final/effective-cosmic.toml`
76. 500 B · `tests/team/evidence/phase4/P4-01.json` · `tests/team/evidence/phase4/native/P4-01.json`
77. 471 B · `tests/team/evidence/phase2/verification/mutation-after/CM-02.diff` · `tests/team/evidence/phase2/verification/mutation-final/CM-02.diff`
78. 460 B · `tests/team/evidence/phase2/closure/mutation-ci-exact/CM-02.diff` · `tests/team/evidence/phase2/final-candidate/mutation-ci-exact/CM-02.diff` · `tests/team/evidence/phase2/independent-closure/ci/mutation/CM-02.diff` · `tests/team/evidence/phase2/independent-closure/final-ci/mutation/CM-02.diff`
79. 437 B · `tests/team/evidence/phase2/closure/final-ci/unit/br02-mcdc.csv` · `tests/team/evidence/phase2/closure/verified/unit/br02-mcdc.csv` · `tests/team/evidence/phase2/final-candidate/final/br02-mcdc.csv` · `tests/team/evidence/phase2/independent-closure/final-ci/unit/br02-mcdc.csv` · `tests/team/evidence/phase2/verification/br02-mcdc.csv` · `tests/team/evidence/phase2/verification/final/br02-mcdc.csv` · `tests/team/evidence/phase2/verification/release/br02-mcdc.csv`
80. 436 B · `tests/team/evidence/phase4/P4-06.json` · `tests/team/evidence/phase4/native/P4-06.json`
81. 421 B · `tests/team/evidence/phase4/P4-02.json` · `tests/team/evidence/phase4/native/P4-02.json`
82. 336 B · `tests/team/evidence/phase2/verification/mutation-after/CM-01.diff` · `tests/team/evidence/phase2/verification/mutation-final/CM-01.diff`
83. 325 B · `tests/team/evidence/phase2/closure/mutation-ci-exact/CM-01.diff` · `tests/team/evidence/phase2/final-candidate/mutation-ci-exact/CM-01.diff` · `tests/team/evidence/phase2/independent-closure/ci/mutation/CM-01.diff` · `tests/team/evidence/phase2/independent-closure/final-ci/mutation/CM-01.diff`
84. 297 B · `tests/team/evidence/phase2/closure/generated-constraint-diff.csv` · `tests/team/evidence/phase2/final-candidate/generated-constraint-diff.csv` · `tests/team/evidence/phase2/independent-closure/generated-constraint-diff.csv` · `tests/team/evidence/phase2/verification/generated-constraint-diff.csv`
85. 242 B · `tests/team/evidence/phase2/closure/sonar-final/hotspots.json` · `tests/team/evidence/phase2/final-candidate/sonar-final/hotspots.json` · `tests/team/evidence/phase2/final-candidate/sonar-final/pre-remediation-hotspots.json` · `tests/team/evidence/phase2/final-candidate/sonar/hotspots.json`
86. 240 B · `tests/team/evidence/phase4/native/transport.json` · `tests/team/evidence/phase4/transport.json`
87. 196 B · `tests/team/evidence/phase4/integrity.json` · `tests/team/evidence/phase4/native/integrity.json`

The scanned relative Markdown links resolved to 721 tracked source-to-target pairs. The explicit reference to the assignment in `docs/team/phase2-compliance.md` is local-only. Two apparent parser misses from API validation patterns are code spans rather than hyperlinks. The Word link ledger verifies exact pinned repository targets separately.

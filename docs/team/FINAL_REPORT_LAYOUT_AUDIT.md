# Final Word report layout and evidence audit

Scope: the same [continuous Word report](MediHub_SQE_Continuous_Report_Verified.docx), read from the checked-out correction revision `046eb030581b2f85f8a8757616a16006140c00bd` and rendered in Microsoft Word print layout before and after correction. The assignment is the locally held seven-page Fall 2026 PDF with the 120-mark rubric. All five technical phases, their native results and the original baseline remain in place.

## Layout and preservation

| Check | Before | After |
|---|---|---|
| Word native page count | 76 | 80 |
| Tables | 52 | 53. One added for the supplementary cross-phase risks. |
| Embedded figures | 22 | 22 with identical media bytes, embedded order and caption text. |
| Original Phase 3–5 screenshots | 20 | All 20; the original Pareto plot and CFG overview are also unchanged. |
| Finding records and primary risks | 66 findings, 10 product and 2 project risks | All retained. Original risk and proposed residual values are unchanged. |
| Page layout | Narrow status, effort, coverage and finding columns | Rebalanced tables, repeated table headers and kept rows intact. Existing Times New Roman body, 12-point size, 1.5 spacing, margins and headings retained. |
| Final section | Three target-versus-actual criteria and production HOLD | Criteria retained, linked run scoped, and HOLD remains the final substantive paragraph. |

**DOCX SHA-256** `8b4084d09c9e28df15cb533757b11696961ab49dfeb3f86e4b1f9c57f865e533`

Microsoft Word's native print layout was rendered to temporary page images and reviewed page by page. Readability and pagination were checked at the affected tables, the Phase 4 dependency figure and the final paragraph. The inspection found no empty pages, table overflow, overlapping text, missing figure or changed aspect ratio. Word reported zero crop offsets on each of the 22 shapes. The authentic pip-audit image remains a terminal summary line; full advisory detail comes from the original JSON.

## Corrections by section

- **§8 Setup.** The prior table described actions. The report now includes executable PowerShell for Python 3.11, optional activation, dependency install, a fresh disposable SQLite path and a fail-closed engine-path guard. It includes the UTF-8 seeder, loopback Flask with outbound mail suppressed, reset by selecting a new path, development database SHA-256 check and isolated unit/API commands. The PowerShell blocks passed the Windows parser. Existing [isolated demo smoke evidence](../../tests/team/evidence/final-reconstruction/windows-setup-smoke.json) covers the seeded localhost configuration. This document change did not rerun the app or historical tools locally.
- **§11 Effort.** Date-wise and task-wise tables were widened so Shaheer and Momin remain intact. Retained 50 hours allocated to each member, 150 total, 144 reported approximate hours through 28 November and six planned hours for 29 November. Original and extended PERT remain 129.83 and 156.50 hours. Totals were recalculated from the original CSV.
- **§12 Original risks.** Reallocated the narrow status column. Each row now states the observed control and any known remaining exposure separately from the proposed residual estimate. Production migration and open policy, dependency and hardening issues remain explicit.
- **§13 Traceability.** Ten rows retain exact rule and risk mappings, verified assertions and real representative test IDs. Concrete browser, unit, API, EP/BVA and MCC links replaced general labels. A key gives the exact artifact basenames. The complete case register is linked and verifies the full inactive-doctor ID, assigned and unassigned doctor readback, and all six role-denial IDs against their saved artifacts.
- **§14.1 White box.** Rebalanced the production inventory columns and used the precise short label “Arcs” for the branch-arc counts. No statements, arcs, scope exclusions or metrics changed.
- **§18.3 and §§21–21.1 Findings.** Removed unrelated crosswalk associations. Supplementary risk IDs SR01–SR06 distinguish accessibility, recovery guidance, public crawl metadata, hardening, dependencies and performance latency from the original scored risks. For example, SR06 covers measured response latency and R05 still covers availability correctness. The original Phase 3 IDs survive as historical crosswalk keys. All 66 records keep their components, impact, context and dispositions, with native sources linked per finding.
- **§19.6 Dependency figure.** Kept the original full terminal image. Added a nearby readable explanation and direct links to the native JSON and terminal log. §19.4 preserves the per-package table and the distinction between 103 native advisory records and 71 alias groups across the recorded 99-package scope.
- **§21.2 AI disclosure.** Kept near the end and added the current actual documentation work. Describes automated verification and Codex layout inspection. The disclosure makes no new claim of personal student verification.
- **§22 Completion.** Three established criteria remain visible with actual results. It explicitly cites the earlier revision's successful native run. The last paragraph still records HOLD. Current PR status can be checked independently through GitHub.

## Hyperlink verification

The [CSV ledger](FINAL_REPORT_HYPERLINK_AUDIT.csv) records 27 unique branch-relative addresses converted to immutable commit URLs, preserved public links and exact references used by the added evidence keys. Each pinned file and directory was verified in the public GitHub tree for `046eb030581b2f85f8a8757616a16006140c00bd`. The AI prompt folder uses a tree URL. Stable GitHub issue, PR and Actions links and the official SonarSource documentation URL remain in place. The checked Actions references distinguish the blocked run, subsequent passing gate and the previously verified report-correction run. Some historical Actions artifacts require GitHub authentication and may expire; the committed evidence remains.

## Remaining limitations

- The report references the existing Phase 2 figure checklist. The author must capture and insert the final Phase 2 screenshots.
- Registration was team-reported and independent proof was unavailable. Personal checks and viva competence remain the responsibility of each student.
- Issues #6, #14 and #15 remain open. The historical fix issues also remain open pending owner closure review. HOLD is a production decision and is consistent with scoped test results.
- Final PDF export and ZIP packaging require the user's review. No submission PDF, ZIP or cleanup was performed.

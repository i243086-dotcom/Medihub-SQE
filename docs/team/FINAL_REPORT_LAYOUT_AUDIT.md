# Final Word report polish and verification

Reviewed on 29 November 2026 against all seven pages of the original assignment and its 120-mark rubric. The input report was the committed DOCX at `f4e09b88e79eb11492e0c89fe0fe4b30010e4379`. The revised report is the same [continuous Word file](MediHub_SQE_Continuous_Report_Verified.docx).

| Problem found | Exact report location | Correction | Verification | Final status |
|---|---|---|---|---|
| Repository links differed in visibility and style | §1, p. 2 | Displayed both complete addresses as blue, underlined Word links. Preserved the MIT licence and baseline SHA. | Checked the visible links in Word, their OOXML targets and HTTP 200 for both public repositories. | Verified |
| Setup duplicated commands, explanations and a summary | §8, pp. 7–9 | Replaced the extended material with one seven-step PowerShell table, one setup-guide link and the saved smoke reference. Keeps Python 3.11, dependencies, temporary SQLite, a fail-closed path check, UTF-8 seeding, local Flask and test/reset instructions. | PowerShell parsed every command. Ran the displayed database guard against a new temporary path. Saved Windows smoke covers the same seeder, loopback server, frontend, login and protected API. | Verified |
| Heading sizes differed and unnecessary manual page breaks separated related content | Throughout | Applied 16 pt bold Word Heading styles, 12 pt justified black Times New Roman body and 1.5 spacing. Removed excess breaks and blank paragraphs while keeping the cover boundary. Kept captions with their figures and text near its headings. | Inspected the named styles, 74 headings, margins and the complete native Microsoft Word render. Figures use single-line image paragraphs to avoid extra vertical whitespace. | Verified |
| Some tables could split in awkward places | Throughout | Repeated table headers, kept whole rows and protected short table groups. Maintained a small separator for distinct adjacent tables. | Checked all table widths against margins and reviewed each rendered page. Original data rows and all 66 finding records remain. | Verified |
| Phase 2 figure context followed the captions and two source links needed the local SonarQube service | §§14–15, pp. 25–51 | Moved explanatory text before each of the 22 Phase 2 images and retained the exact captions. Linked the two dashboard sources to immutable PNGs from the verified local capture. | Checked all 44 media hashes, their order, dimensions, original captions and zero crop. Linked files checked at the pinned revision. | Verified |
| Individual use-case actions and postconditions were only in the appendix | §14.4.1–14.4.6, pp. 39–43 | Added six formal flow tables alongside the existing summaries. Each lists the regular, two alternative and two exception actions with expected display and SQLite postconditions. | Matched all 30 native test IDs to passing historical Chromium JUnit records. | Verified |
| GitHub dispositions needed to distinguish integrated fixes from rollout | §15.1, p. 52 | Recorded all nine open issues and separated four validation issues eligible for owner-approved closure from the two migration-dependent integrity defects. | Verified every issue, the two fix commits in main and native test records. Existing issue comments already link verification. | Verified |
| Final formatting and release evidence needed a preservation check | §§21–22, pp. 77–95 | Preserved findings and risk links, AI use near the end, the three actual-versus-target release criteria and the final HOLD paragraph. | Compared original text, all findings tables and the final paragraph to the committed input. | Verified |

## Word checks

- **93 → 95 pages**, **53 → 59 tables**, **44 → 44 figures**. All 22 genuine Phase 2 images, 20 original Phase 3–5 screenshots, the CFG and the Pareto chart are byte-for-byte intact.
- No blank pages, clipped figures, table overflow, or stranded table headers were found in the full Word render. Figures and short tables can leave whitespace when they need to stay together.
- **79 distinct linked destinations** checked. Git verified 58 pinned file or directory targets, and 21 live links returned HTTP 200. Broken targets found after correction: **0**. The live localhost dashboard address remains in the reproduction notes and requires a running service.
- DOCX SHA-256 `55ad17c36019cdd9b1cb2c04acde35f58e5321c7af0e9300fbe380119224929b`
- The protected development SQLite database retained SHA-256 `27be0512bd93cfadb49d7819cff68fe6088334b50b1d2f5a9489d488df6554f5`. The baseline tag still resolves to `e58ce855f5fb0c725ece13fa0a44d25486078465`.

## Assignment coverage

| Rubric group | Word evidence reviewed | Limits retained |
|---|---|---|
| System and scope | §§1–9. Both repositories, baseline, two linked workflows, shared record, 10 requirements, four rules, roles, setup and reset. | Authentic section registration proof unavailable. |
| Analysis, test plan, estimates, risk and traceability | §§10–14.1. Sonar metrics, source-linked CFG, PERT and reported effort, product and project risks, exit criteria and requirements coverage. | Reported hours are approximate. The Sonar file metric is broader than the function calculation. |
| White-box, API and generation | §§14.1–14.3. Scoped statement and branch counts, MCC, MC/DC, decision and transition coverage, EP/BVA, two changed proposal constraints, API results and readback. | Modeled MC/DC, scope exclusions and unresolved API/UI policy are explicit. |
| Use cases and browser automation | §14.4. Six formal use cases, 30 flows and verified SQLite postconditions. | Historical Chromium results retain their revision. |
| Mutation and gated CI | §14.5. Native Cosmic Ray, both custom operators, survivor evidence, failed and corrected gates. | Archived findings are tied to the measured scope and revision. |
| Usability and accessibility | §18. Two automated tasks, keyboard evidence, Lighthouse and axe before/after. | Residual accessibility findings remain visible. |
| Defensive security | §19. Routes, roles, allowed and denied actions, passive ZAP, dependency audit and corrective actions. | #14 and #15 remain open. |
| Performance and recovery | §20. Predeclared thresholds, four k6 runs, p95 and throughput, one controlled rollback and retry. | Loopback workload and pre-commit failure scope. |
| Defects, RCA, monitoring and completion | §§15–16 and 21–22. Five Whys, fishbone, Pareto, GQM, findings and risks, three release criteria and HOLD. | Existing-database rollout and policy approval remain pending. |
| Viva, ownership and AI use | §§11 and 21.2. Allocation, AI-use table and preserved prompts. | Individual viva and authentic contribution verification remain with the team. |

The supporting [full rubric audit](FINAL_RUBRIC_AUDIT.md) retains earlier checkpoint detail. The [issue lifecycle](DEFECT_LIFECYCLE_AND_GQM.md) and [screenshot ledger](PHASE2_SCREENSHOT_VERIFICATION.md) record the current document review.

# Proposed submission cleanup

**NOT EXECUTED — USER APPROVAL REQUIRED**

The assignment requires a ZIP of the Git repository, including `.git`, runnable scripts, test data, CI and authentic evidence. The project is already organized by phase. The lowest-risk future packaging approach is to preserve all tracked paths and history in the approved checkout and omit only reviewed local material from the packaging copy. See the [complete inventory](FINAL_REPOSITORY_INVENTORY.md) and the [individual Markdown assessment](FINAL_MARKDOWN_INVENTORY.md).

## Recommended disposition

| Treatment | Files and folders | Dependency and approval |
|---|---|---|
| **Keep — essential** | `.git/`, `.github/workflows/phase2-quality.yml`, tracked backend and frontend, root package/config files, `tests/team/{unit,api,e2e,phase3,phase4,phase5,tools,data}/` | CI, package resolution, Flask imports, Playwright assets and generated API inputs depend on present paths. History is mandatory. Leave these unchanged. |
| **Keep — essential** | `README.md`, `docs/setup.md`, continuous Word report, final rubric and traceability, technical audit, use cases, plan, schedule, AI record and prompts, and phase evidence indexes | README, Word, tables, run commands and viva references depend on these. A pin to an old commit still works after relocation, but the local ZIP and newer links would not. |
| **Keep — essential** | Phase 1 baseline, pytest/coverage, MCC/MC/DC, EP/BVA, use-case evidence, Cosmic Ray, native Sonar/CI, Lighthouse and axe, ZAP and pip-audit, and k6 and recovery evidence | Original formats and relative assets prove separate runs. Raw evidence and provenance are required. Keep entire HTML export directories and paired XML, JSON, CSS, images, logs and metadata. |
| **Keep — supporting history** | Upstream docs and `screenshots/`; `docs/team/progress/`; archived Phase 2 verification, candidate, closure and release outputs; earlier accessibility, security and k6 runs | Some records document failures or used to support native before/after evidence. Preserve current tracked paths. The final evidence indexes identify which revisions are authoritative for which result. |
| **Review — possible redundancy only** | Three `booking-cfg.md` paths, repeated browser PNGs/assets, same-byte Sonar/coverage outputs and overlapping Phase 3 finding docs | Prefer current linked guides and the native report indexes for reading. Differences in run metadata or links prohibit blanket deduplication. The inventory lists the exact matches. Any future move requires your approval, a search for inbound links and script paths, updated citations, and working-report checks. Leave repository history intact. |
| **Local only** | Untracked `AUDIT_PHASE1_TO_5.md`, ignored `docs/team/_codex_inputs/`, `backend/instance/`, user data/configuration and tool installers | Keep these locally. The project archive does not need the assignment PDF or Word backups. A historical checklist points to the local PDF, so a recipient needs their supplied copy for that link. Decide whether to share the independent audit separately. Keep the protected database outside the ZIP. |
| **Generated/temporary** | `.venv/`, bytecode, `.pytest_cache/`, `.scannerwork/`, root `.coverage`, local `debug.log`, owner files and working render caches | Leave these locally or regenerate. Exclude from a future ZIP only after reviewing ignored entries. Some ignored Phase 2 coverage outputs sit next to tracked reports, which remain part of the submission. |

## Canonical reading order

1. [Root README](../../README.md) for entry, baseline and runnable instructions.
2. [Windows setup](../setup.md#windows-sqe-demo-with-isolated-synthetic-data) for the isolated demo and team test commands.
3. [Continuous Word report](MediHub_SQE_Continuous_Report_Verified.docx) and [rubric audit](FINAL_RUBRIC_AUDIT.md) for the assessment.
4. [Exact requirements matrix](REQUIREMENTS_TRACEABILITY.md), [phase evidence index](../../tests/team/evidence/final-reconstruction/README.md) and the native [Phase 3](../../tests/team/evidence/phase3/native/README.md), [Phase 4](../../tests/team/evidence/phase4/native/README.md) and [Phase 5](../../tests/team/evidence/phase5/README.md) indexes for original outputs.
5. [Schedule](project-schedule-and-effort.md), [defect lifecycle](DEFECT_LIFECYCLE_AND_GQM.md), [AI prompts](ai_prompts/) and [submission checklist](SUBMISSION_CHECKLIST.md) for supporting records.

## Proposed packaging layout

```text
Medihub/
  .git/                 Existing history and baseline tag
  .github/workflows/    Existing protected jobs
  backend/ frontend/   Existing application paths
  docs/                 Canonical guidance and supporting documentation
    team/               Report, test management, original prompts and history
  screenshots/          Existing upstream reference figures
  tests/team/           Runners, asserted tests, generator/spec and generated data
    evidence/           Original phase folders, archived runs and audit indexes
  README.md             Existing project entry point
  ...                   Other tracked root files in their existing locations
```

The current layout already matches this proposal. The only proposed exclusions apply to a future packaging copy. Renaming source, tests, CI, or evidence now could break imports, path filters, generated-case loading, HTML resource references or Word links. There is no benefit to rewriting history. No relocation or archive operation is proposed for immediate execution.

## Before the future package is created

- Choose the exact reviewed commit and check for intended modifications or untracked Phase 2 figures. Uncommitted changes do not travel in a fresh clone. Save and review any intended new figures before selecting the submission revision.
- Use a full Git checkout with its hidden `.git` directory and the baseline tag. GitHub's source ZIP and `git archive` omit Git metadata. Verify the archive after you create it by checking the hidden metadata, tests and evidence paths.
- Keep the exact published PDF/ZIP naming pattern from the [submission checklist](SUBMISSION_CHECKLIST.md). Verify ZIP membership before submitting, particularly local SQLite, installed tools, secrets, local diagnostic inputs and caches.
- Keep the existing production HOLD decision in the final PDF. The accepted localhost results leave migration approval, reopening policy and the open browser/dependency risks outside a production release decision.

# Phase 2 manual screenshot guide

The [screenshot verification ledger](PHASE2_SCREENSHOT_VERIFICATION.md) lists the captured interfaces, revisions and exact Word placements. The directions below are for reproducing the views. Use native dashboards, native HTML, real terminal output and GitHub pages. Keep saved raw reports as source evidence.

## Common Windows setup and capture

1. Open PowerShell at D:\SQE_Project\Medihub. Set the following variables. Open the files in a browser without resaving native reports.

       $py = (Resolve-Path '.venv\Scripts\python.exe').Path
       $v = 'tests/team/evidence/phase2/independent-closure/final-ci'
       $out = 'tests/team/evidence/final-audit/screenshots'
       New-Item -ItemType Directory -Force $out | Out-Null
       & $py --version
       Get-Command gh, docker -ErrorAction SilentlyContinue

2. Maximize the chosen window. Use browser zoom or terminal font size until labels and results are readable together. Include the tool or artifact name and the distinguishing commit, report title or run ID where possible. Do not show logins, tokens or private data.
3. Press **Win + Shift + S**, select **Window snip** for the whole app window or select the full report panel with **Rectangular snip**, and open the Snipping Tool preview. Press **Ctrl+S**, choose PNG and save using the exact name below in **tests/team/evidence/final-audit/screenshots/**. For wide evidence, use two separately named PNGs. Preserve the PNG as captured.
4. Open each saved file in Photos at 100%. Check that all intended columns, axes, numbers and legends are visible and readable. Compare with the source or run. Record the source path/URL and revision in the caption or adjacent text. When inserting, fit the complete PNG inside the existing Word margins with locked aspect ratio and no crop.

## P2-01 SonarQube metrics and ratings

- **Tool and availability:** Browser, existing SonarQube container and valid local browser session. Install or start the existing services only when necessary.
- **Launch:** MediHub may stay off. In Docker Desktop locate the existing SonarQube container bound to port 9001. Start that container if stopped. Preserve its existing data.
- **Open and capture:** Sign into the [local SonarQube Summary](http://127.0.0.1:9001/summary/overall?id=medihub-phase2-candidate). Select Overall Code and open Reporting → Measures. Verify the revision in the authenticated [project analysis history API](http://127.0.0.1:9001/api/project_analyses/search?project=medihub-phase2-candidate&ps=1). Use the API only to verify the revision.
- **Expected:** The captured local revision **ed84dd3cc0b2be87a931222ad210ce38648d1080** shows a passed gate, Security A, Reliability D, Maintainability A, 44.6% coverage and 1.1% duplication. The archived CI rating belongs to a separate scan. **Fresh run:** no.
- **Save:** **P2-01-sonarqube.png**. Caption **Figure 2.1. Live SonarQube quality gate and Overall Code ratings.** Insert in **§14.1**. Confirm the revision and scope are legible.

## P2-02 coverage.py and scoped totals

- **Tool and availability:** coverage.py 7.17.4 with native HTML. Confirm **& $py -m coverage --version**.
- **Open and capture:** Open **$v/unit/htmlcov/index.html** in Edge or Chrome and open **backend/routes/patient.py** from the file list. For the separate appointment scope, run the scope utility against the existing native data in PowerShell with a temporary output path.
- **Expected:** The scope record displays **720/720 statements and 234/234 branch arcs**. The wider HTML shows 80% statement, 67% branch and 77% combined. Run the saved-data scope calculation with **& $py tests/team/tools/phase2_metrics.py coverage "$v/unit/coverage.json" "$env:TEMP/medihub-p2-scoped.json" --enforce**.
- **Fresh run:** no. If the native report is absent, record a new run in a temporary path only.

       $tmp = Join-Path $env:TEMP ('medihub-p2-cov-' + (Get-Date -Format yyyyMMddHHmmss))
       New-Item -ItemType Directory $tmp | Out-Null
       & $py -m pytest -p no:cacheprovider tests/team/unit -q --cov=backend --cov-branch --cov-report="json:$tmp/coverage.json" --cov-report="html:$tmp/htmlcov"
       & $py tests/team/tools/phase2_metrics.py coverage "$tmp/coverage.json" "$tmp/scoped.json" --enforce

- **Save:** **P2-02-coverage.png**, optionally **P2-02b-scoped.png**. Caption **Figure 2.2. Native coverage.py and the separate appointment-scope statement and branch counts.** Insert in **§14.1**. Keep the denominator labels visible.

## P2-03 MCC and MC/DC

- **Tool and availability:** pytest 9.2.0 and the repository MCC/MC/DC verifier. Confirm **& $py -m pytest --version**.
- **Open and capture:** Run the focused isolated pytest commands below. Use verbose test IDs for the all-true and six one-false cases. Use the fresh JUnit as input to the repository MCC/MC/DC verifier. Capture its genuine terminal summary separately where needed.
- **Expected:** Original execution covers **64 unique cases**, and the pair file lists **six pairs using seven combinations**. Compare the all-true row and each one-false row. Use a fresh, targeted isolated run for a genuine terminal capture. Run these commands from a disposable source copy, using the absolute venv Python path set above.

       $junit = Join-Path $env:TEMP ("medihub-mcc-" + [Guid]::NewGuid())
       New-Item -ItemType Directory $junit | Out-Null
       & $py -m pytest -p no:cacheprovider tests/team/unit/test_appointment_rules.py -k br02_all_combinations -v --junitxml="$junit/mcc.xml"
       & $py tests/team/tools/phase2_metrics.py mcc "$junit/mcc.xml" "$junit"
- **Save:** **P2-03-mcc-mcdc.png**, optionally **P2-03b-mcc-native.png**. Caption **Figure 2.3. Executed booking decision combinations and independent MC/DC pairs.** Insert in **§14.2**. Keep column labels and original IDs in frame.

## P2-04 EP/BVA generation

- **Tool and availability:** Python 3.11.9 and the repository OpenAPI generator. Confirm **& $py --version** and **& $py tests/team/tools/generate_appointment_cases.py --help**.
- **Open and capture:** Run both generator commands below in PowerShell and capture the real case totals and checksums. Keep the proposed run labeled separately.
- **Expected and command:** A fresh generator run is appropriate here. It is data-only and writes to temporary files. The active run prints **1.4.0: 262 generated cases**. Compare hashes and label the other output proposed.

       $a = Join-Path $env:TEMP ('medihub-p2-active-' + [Guid]::NewGuid().ToString('N') + '.json')
       $b = Join-Path $env:TEMP ('medihub-p2-proposed-' + [Guid]::NewGuid().ToString('N') + '.json')
       & $py tests/team/tools/generate_appointment_cases.py tests/team/data/appointments.openapi.yaml $a
       & $py tests/team/tools/generate_appointment_cases.py tests/team/data/appointments.openapi.yaml $b --overlay tests/team/data/appointments.proposed-v2.yaml
       Get-FileHash $a,tests/team/data/appointment_cases.json,$b,tests/team/data/appointment_cases_proposed.json

- **Save:** **P2-04-ep-bva-generator.png**. Caption **Figure 2.4. Deterministic OpenAPI test-case generation and an original EP/BVA case.** Insert in **§14.3**. Show the command, versions, generated totals and hash comparison.

## P2-05 API/integration pytest report

- **Tool and availability:** pytest 9.2.0, pytest-html 4.2.0 or real GitHub Actions job. Confirm **& $py -m pytest --version**.
- **Open and capture:** Use an actual API/integration GitHub Actions job or a real pytest or pytest-html execution with isolated fixtures. Show the executed case IDs and the resulting classification. The historical API-only archive is 336 cases. The new full API/integration report records 372.
- **Expected:** The captured fresh API and integration run recorded **372 passed**, zero failures, errors or skips. Keep the older 336-test API-only archive distinct. For a fresh runner view, run **& $py -m pytest -p no:cacheprovider tests/team/api --html="$env:TEMP/medihub-p2-api.html" --self-contained-html** in a disposable source copy.
- **Save:** **P2-05-pytest-api.png**. Caption **Figure 2.5. Actual pytest-html API and integration results.** Insert in **§14.3**. Use two shots if the test identity and row status cannot fit in one.

## P2-06 Playwright browser flows

- **Tool and availability:** Playwright Python 1.65.2, pytest-playwright and pytest-html 4.2.0. Confirm **& $py -m playwright --version** and **& $py -m pip show pytest-html**. Chrome or Edge can read a saved report without launching Chromium.
- **Launch and services:** Neither service is needed. Open the original pytest-html browser report from [run 46160598144](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/46160598144). The repository also archives an earlier report at **$v/browser/browser.html**. Show **30 passed**, then filter or search **uc01** through **uc06** and expand representative flow output. Use **$v/browser/browser.xml** for exact nodes. This is pytest-html output from a Playwright suite.
- **Expected:** **30 pass**, zero failed or skipped. Confirm representative **N, A1, A2, E1, E2** IDs and saved screenshots. **Fresh run:** no.
- **Save:** **P2-06-playwright-flows.png**. Caption **Figure 2.6. Executed Chromium use-case flows with their native pytest result and postcondition assertions.** Insert in **§14.4**. Keep report totals, suite identity and readable case rows.

## P2-07 Cosmic Ray

- **Tool and availability:** Cosmic Ray native CLI and the repository custom operator runner. Confirm **& .venv/Scripts/cosmic-ray.exe --version** and **Get-Command .venv/Scripts/cr-report.exe**.
- **Open and capture:** Use Cosmic Ray’s native **cr-report** against a disposable session built from the preserved native job export, with exact executed job IDs and outcomes checked. The two custom kills can be captured from a fresh **phase2_mutation.py --custom-only** run in a disposable source copy. A full standard mutation rerun is unnecessary.
- **Expected:** **144 killed, 2 surviving, 146 executed; 98.63%**, both custom operators killed. The score keeps both survivors in the denominator. **Fresh run:** no. If a demonstration is required, **& $py tests/team/tools/phase2_mutation.py "$env:TEMP/medihub-mutation-viva" --enforce** runs in a disposable source copy. Use a new path.
- **Save:** **P2-07-cosmic-ray.png**. Caption **Figure 2.7. Cosmic Ray mutation score and the two killed custom operators.** Insert in **§14.5**. Include raw operator or run identity where readable.

## P2-08 blocked GitHub Actions run

- **Tool and availability:** Browser and GitHub Actions. Optional **gh --version**. Sign in only if prompted. MediHub and local Sonar/Docker are unnecessary.
- **Launch and click:** Open [run 45662563964](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45662563964). Click **Summary**, **SonarQube full scan** and **Loopback deployment demonstration**. Original saved state is **tests/team/evidence/phase2/release-gate/deployment-blocked-run.json**.
- **Expected:** Sonar failed and preview was skipped on PR #11's tested head **1ba21e8**. Use **gh run view 45662563964** if the job graph is collapsed. **Fresh run:** no.
- **Save:** **P2-08-actions-blocked.png**. Caption **Figure 2.8. Failed Sonar gate and skipped loopback preview on the original PR run.** Insert in **§14.5**. Keep run ID and failed/skipped outcomes visible.

## P2-09 corrected passing GitHub Actions run

- **Tool and availability:** Browser/GitHub Actions. Optional **gh --version**. Neither local service is needed.
- **Launch and click:** Open [run 45663975402](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45663975402), click **Summary** and view six required jobs plus the loopback preview. For the input-specific fix also open [before](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45217711369/job/137843248708) and [after](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45218777165/job/137847005597). Use **gh run view 45663975402** if necessary.
- **Expected:** All six jobs and loopback preview pass. Booking regression moves from **3 failed plus 1 pass to 4 pass** in the linked earlier pair. **Fresh run:** no.
- **Save:** **P2-09-actions-passing.png**. Caption **Figure 2.9. Passing protected checks and successful local preview on the corrected revision.** Insert in **§14.5**. Include run ID and candidate context.

## P2-10 representative issue and RCA

- **Tool and availability:** Browser and GitHub Issues. Neither local service is needed.
- **Open and capture:** Open [Issue #5](https://github.com/i243086-dotcom/Medihub-SQE/issues/5) for the actual issue state and original verified correction comment. Open the [tracked Five Whys rendered by GitHub](https://github.com/i243086-dotcom/Medihub-SQE/blob/a7c30a7679f533b7d537963789fc741489a3503f/docs/team/phase2-defect-and-risk-report.md).
- **Expected:** Rebooking defect is high/high and fix-verified in the audited state. If the issue state changes by capture time, use the actual visible issue state and caption date. **Fresh run:** no.
- **Save:** **P2-10-issue-rca.png**, optionally **P2-10b-rca.png**. Caption **Figure 2.10. Recorded rebooking defect, current tracking state and verified RCA.** Insert in **§15**. Retain issue number and links.

Optional **P2-11-booking-readback.png** may show a genuine existing UC03 or UC05 browser screenshot beside the native case. Open the original from **$v/browser/screenshots/** and identify the exact test ID. Neither service nor rerun is required. Caption **Figure 2.11. Booking or cancellation screen and its linked SQLite postcondition.** Insert in **§14.4**.

## Capture and insertion checklist

| Figure | Capture | Insert and verify |
|---|---|---|
| P2-01 Sonar | Pending | §14.1, verify revision |
| P2-02 Coverage | Pending | §14.1, verify both denominators |
| P2-03 MCC/MC/DC | Pending | §14.2, verify original IDs |
| P2-04 Generator | Pending | §14.3, verify active vs proposed |
| P2-05 API | Pending | §14.3, verify run scope and row evidence |
| P2-06 Browser | Pending | §14.4, verify total and flow identities |
| P2-07 Mutation | Pending | §14.5, verify denominator and custom kills |
| P2-08 Blocked run | Pending | §14.5, keep failure and skip visible |
| P2-09 Passing run | Pending | §14.5, keep run ID and all jobs visible |
| P2-10 Issue/RCA | Pending | §15, quote the actual visible issue state |

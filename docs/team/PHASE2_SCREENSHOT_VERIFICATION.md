# Phase 2 screenshot verification

Checking the on-screen source and the resulting PNG was required before insertion. Native reports and CI artifacts remain at their original locations. The fresh local runs used a disposable copy at `a7c30a7679f533b7d537963789fc741489a3503f` and in-memory SQLite fixtures.

## Evidence categories

| Figure | Actual interface | Execution or source | Observed result | Validation and placement |
|---|---|---|---|---|
| P2-01 | Live SonarQube in Chrome | Local analysis `3b709cec-3de4-44fd-a51f-fb71ad83113b`, revision `ed84dd3cc0b2be87a931222ad210ce38648d1080` (2026-11-24 18:23:02 UTC). Matched to the latest entry in the authenticated project-analyses API. This is a distinct scan from the archived CI analysis. | Quality Gate passed. Overall Code: Security A (0 open issues), Reliability D (15 open issues), Maintainability A (15 open issues), 44.6% coverage, 1.1% duplication and 7.3k lines of code. Measures confirms 44.6%. The native dashboard shows an analysis warning. | Verified, §14.1 |
| P2-02 | coverage.py 7.17.4 HTML in Chromium and PowerShell | [run 45653206386](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45653206386) at PR #11 head `0d175f4`. PowerShell ran the repository coverage utility on the preserved native JSON. | Wider HTML summary 80% statement, 67% branch and 77% combined. The full patient route shows 237/276 statements and 84% combined. The distinct appointment scope is 720/720 statements and 234/234 branch arcs. | Verified, §14.1 |
| P2-03 | pytest 9.2.0 and independent pair verifier in PowerShell | Fresh local full MCC and focused verbose pytest executions. Pair checker read the fresh native JUnit and source-linked decision tables. | 64 passed, 71 deselected and 32 warnings. Six verified unique-cause pairs from seven executed input combinations. Focused subset 7 passed, 128 deselected and 6 warnings. | Verified, §14.2 |
| P2-04 | Python 3.11.9 repository OpenAPI generator in PowerShell | Fresh active OpenAPI 1.4.0 and separate 2.0.0-proposed generations to temporary paths. | 262 cases each. Both output SHA-256 values match their corresponding committed files. These are generator results. | Verified, §14.3 |
| P2-05 | pytest 9.2.0 and pytest-html 4.2.0 in Chromium, plus PowerShell | Fresh API and integration suite, then a two-case pytest readback run using native JUnit assertion properties. | 372 passed, zero failed, skipped or errors, with 83 warnings. The 09:01 booking returned 200 and added one row. The 13:01 case returned 400 and added zero rows. | Verified, §14.3 |
| P2-06 | Archived pytest-html 4.2.0 from Playwright-driven Chromium in Chromium | [run 46160598144](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/46160598144) at PR #19 head `744697b`. | 30 passed, zero failed or skipped. All UC01–UC06 normal, alternative and exception flow IDs verified in the report. | Verified, §14.4 |
| P2-07 | Cosmic Ray native `cr-report` and the repository custom runner in PowerShell | Preserved native dump from [run 45653206386](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45653206386) head `0d175f4`; exact executed jobs and outcomes restored into a disposable Cosmic Ray `WorkDB`. The 391 original filtered jobs remain in the export. Custom operators ran fresh in separate copies. | 146 executed, 144 killed, two survived, 98.63%. CM-01 and CM-02 both killed. The standard mutation suite was not rerun. | Verified, §14.5 |
| P2-08 | Live GitHub Actions Summary in Chromium | [run 45662563964](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45662563964) at PR #11 head `1ba21e8`. | Failed SonarQube job, skipped loopback preview. | Verified, §14.5 |
| P2-09 | Live GitHub Actions summaries in Chromium | Historical fix [run 45663975402](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/45663975402) at `1c6fb69`; separate pre-replacement [run 46171247328](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/46171247328) at PR #19 head `a7c30a7`. | Both runs display six quality checks and the loopback preview passing. | Verified, §14.5 |
| P2-10 | Live GitHub issue pages and GitHub-rendered HTML in Chromium | [Issue #5](https://github.com/i243086-dotcom/Medihub-SQE/issues/5), tracked RCA at `a7c30a7`, and original regression comment citing `ff80556`. | Issue open, labels severity-high, priority-high and status-fix-verified. RCA identifies the all-status unique key. The verification comment records three HTTP 200 responses and separate cancelled and booked rows after the booked-only fix. | Verified, §15 |

## New images embedded in Word

| PNG | Caption | Word page | SHA-256 |
|---|---|---:|---|
| [P2-01-sonarqube.png](../../tests/team/evidence/final-audit/screenshots/P2-01-sonarqube.png) | Figure 2.1. Live SonarQube quality gate and Overall Code ratings. | 25 | `fd1faf5776991f895fd6bceaa46d6c6422f7803db275380a91e87ecd560ae126` |
| [P2-01b-sonar-measures.png](../../tests/team/evidence/final-audit/screenshots/P2-01b-sonar-measures.png) | Figure 2.1a. Live SonarQube Measures with production coverage by file. | 25 | `0f745a7dcbfecf0b8be503bb1cb10b9bb90de8ecda3e6d54cc1ce4f4e93f905e` |
| [P2-02-coverage.png](../../tests/team/evidence/final-audit/screenshots/P2-02-coverage.png) | Figure 2.2. Native coverage.py file and branch report. | 29 | `13f11684a883fc82976fc6e2f447262b9fea823e8fabb9f5c4edec610e995d82` |
| [P2-02b-scoped.png](../../tests/team/evidence/final-audit/screenshots/P2-02b-scoped.png) | Figure 2.2a. Appointment-scope calculation from the original coverage report. | 30 | `558fdea05230c133068a9dc242d5b623d1745d8729fe4e8cf417cf73d89204a1` |
| [P2-02c-patient-route.png](../../tests/team/evidence/final-audit/screenshots/P2-02c-patient-route.png) | Figure 2.2b. Full patient route file in the native coverage.py report. | 30 | `75aaf42319c53b03d6ac5deba7c372d90b6fc5274e6d938fbd19f53ebe3fe87e` |
| [P2-03-mcc-mcdc.png](../../tests/team/evidence/final-audit/screenshots/P2-03-mcc-mcdc.png) | Figure 2.3. Actual pytest execution of all 64 BR-02 combinations. | 32 | `f415502e640a3d309069ae27d628b880e4802bcca59aead472b10944995c6818` |
| [P2-03b-mcc-native.png](../../tests/team/evidence/final-audit/screenshots/P2-03b-mcc-native.png) | Figure 2.3a. Independent verification of the six MC/DC pairs. | 33 | `c71900f36920a723a06bae44bfdcaac167f335cc07d6220620205936530a0e49` |
| [P2-03c-pytest-pairs.png](../../tests/team/evidence/final-audit/screenshots/P2-03c-pytest-pairs.png) | Figure 2.3b. Native pytest case IDs for the seven MC/DC inputs. | 33 | `53093dd4edc619d835e045b27dfcd9710771afbfb819383a9f859760469de616` |
| [P2-04-ep-bva-generator.png](../../tests/team/evidence/final-audit/screenshots/P2-04-ep-bva-generator.png) | Figure 2.4. Live OpenAPI generator execution and deterministic output checks. | 34 | `8e1c789481a08461c881226c3c87100a64bcf382862ee49b27ba470717f24a90` |
| [P2-05-pytest-api.png](../../tests/team/evidence/final-audit/screenshots/P2-05-pytest-api.png) | Figure 2.5. Actual pytest-html API and integration results. | 36 | `a068f621603ceef366024bb52be43783c041333a26e5da36bbfddd64c54026a9` |
| [P2-05b-api-readback.png](../../tests/team/evidence/final-audit/screenshots/P2-05b-api-readback.png) | Figure 2.5a. Fresh pytest boundary execution and verified SQLite postconditions. | 37 | `fd76fc5de41a78c41e0d38f4014ee57f8b9975d9b7a70f94479ccf0fadf9e609` |
| [P2-06-playwright-flows.png](../../tests/team/evidence/final-audit/screenshots/P2-06-playwright-flows.png) | Figure 2.6. Original pytest-html report from Playwright-driven Chromium. | 44 | `e82eb1cb9e3acb4c695a5a889afacf7e2ba13007d353c42783e8d2c514cdb36c` |
| [P2-06b-playwright-case-identities.png](../../tests/team/evidence/final-audit/screenshots/P2-06b-playwright-case-identities.png) | Figure 2.6a. Normal, alternative and exception case identities across UC01–UC06. | 45 | `75ba7fca49bfd32a7d507acc62a9610db1d028970b4f8265647911bd63e52c63` |
| [P2-07-cosmic-ray.png](../../tests/team/evidence/final-audit/screenshots/P2-07-cosmic-ray.png) | Figure 2.7. Cosmic Ray native report of the archived executed-mutation scope. | 46 | `a0b95ff9468cdaa701e339d071e29ff2ea3d1dfa79fa47345f950db403dbeaa2` |
| [P2-07b-custom-mutants.png](../../tests/team/evidence/final-audit/screenshots/P2-07b-custom-mutants.png) | Figure 2.7a. Actual execution of the two separate custom mutation operators. | 46 | `e6d362396579fa939c5c6c0c1d782152d93f6173af34140794339f583b748546` |
| [P2-08-actions-blocked.png](../../tests/team/evidence/final-audit/screenshots/P2-08-actions-blocked.png) | Figure 2.8. Failed SonarQube gate and skipped loopback preview on the original PR run. | 47 | `6a3bf17315cc5563b02b2b62935108a99ec025d11f1d1774af0294c3de337afd` |
| [P2-09-actions-passing.png](../../tests/team/evidence/final-audit/screenshots/P2-09-actions-passing.png) | Figure 2.9. Passing protected checks and successful loopback preview on the corrected revision. | 48 | `b9caf679fee39d8fc5d154b2b70e3582043d2c57ef8a56f86e445bf3d9798d03` |
| [P2-09b-actions-current.png](../../tests/team/evidence/final-audit/screenshots/P2-09b-actions-current.png) | Figure 2.9a. Passing PR #19 revision used as the screenshot replacement baseline. | 49 | `b22e5f610320e4a9c23a7f2a18322d5a0fd69e8d0d8be61ed637ea119a80780d` |
| [P2-10-issue-rca.png](../../tests/team/evidence/final-audit/screenshots/P2-10-issue-rca.png) | Figure 2.10. Current tracking state of the cancelled-slot rebooking defect. | 51 | `3b2d1ccba1908e36ba6997afb23501391914a49fb25058b2acba86b0b9a63f9a` |
| [P2-10d-labels.png](../../tests/team/evidence/final-audit/screenshots/P2-10d-labels.png) | Figure 2.10a. Current severity, priority and verification labels on Issue #5. | 51 | `1419336eb32cda97c9365f0544b1bf90ea59625cba75456d4c510f3237a62ae0` |
| [P2-10b-rca.png](../../tests/team/evidence/final-audit/screenshots/P2-10b-rca.png) | Figure 2.10b. Five Whys as rendered by GitHub from the tracked RCA. | 51 | `d6b8ed95e38406776d1575b0208ba7815dc89726331b062a52541f3417033788` |
| [P2-10c-issue-fix.png](../../tests/team/evidence/final-audit/screenshots/P2-10c-issue-fix.png) | Figure 2.10c. GitHub’s rendered regression verification comment. | 51 | `d29e28d19853f32042e821d16089544228b569189f19eb92e725d891ab041b28` |

## Previous figure inventory

The previous image references below were checked against the original DOCX and screenshot hashes before editing. All 20 relationships were removed from the active document. Superseded PNGs were replaced at the same path or removed where the filename is no longer used.

| Old Word reference | Previous PNG | Previous insertion heading | Previous source type |
|---|---|---|---|
| `rId95` | `P2-01-sonarqube.png` | 14.1 Reproduction and evidence | Source editor |
| `rId97` | `P2-01b-sonar-revision.png` | 14.1 Reproduction and evidence | Source editor |
| `rId98` | `P2-01c-sonar-ratings.png` | 14.1 Reproduction and evidence | Source editor |
| `rId99` | `P2-02-coverage.png` | White-box production inventory | Native coverage.py HTML |
| `rId101` | `P2-02b-scoped.png` | White-box production inventory | Source editor |
| `rId103` | `P2-03-mcc-mcdc.png` | Traditional MC/DC for the modeled decision | Source editor |
| `rId105` | `P2-03b-mcc-native.png` | Traditional MC/DC for the modeled decision | Original XML in Chromium |
| `rId107` | `P2-04-ep-bva-generator.png` | 14.3 Boundaries, transitions and generated API cases | Source editor |
| `rId109` | `P2-04b-generation-log.png` | 14.3 Boundaries, transitions and generated API cases | Saved log in viewer |
| `rId111` | `P2-04c-proposed-overlay.png` | 14.3 Boundaries, transitions and generated API cases | Source editor |
| `rId113` | `P2-05-pytest-api.png` | API input and boundary audit | Original XML in Chromium |
| `rId114` | `P2-05b-api-readback.png` | API input and boundary audit | Source editor |
| `rId115` | `P2-06-playwright-flows.png` | Formal actors, triggers and persisted outcomes | Native pytest-html |
| `rId117` | `P2-07-cosmic-ray.png` | 14.5 Mutation and CI | Source editor |
| `rId119` | `P2-07b-custom-kills.png` | 14.5 Mutation and CI | Source editor |
| `rId120` | `P2-08-actions-blocked.png` | 14.5 Mutation and CI | Historical GitHub Actions |
| `rId121` | `P2-09-actions-passing.png` | 14.5 Mutation and CI | Historical GitHub Actions |
| `rId122` | `P2-10-issue-rca.png` | Integrity corrective actions and prevention | Live GitHub issue |
| `rId123` | `P2-10c-issue-labels.png` | Integrity corrective actions and prevention | Live GitHub issue list |
| `rId124` | `P2-10b-rca-source.png` | Integrity corrective actions and prevention | Source editor |

The separate [earlier local dashboard PNG](../../tests/team/evidence/final-audit/screenshots/P2-01-original-local-dashboard.png) predates the embedded replacement set. It remains an archived image and does not identify the revision needed for this replacement.

## Word layout checks

- Microsoft Word print-layout render, 93 pages before and 93 after. All pages inspected. No empty pages.
- 44 inline images. All 22 pre-existing figures matched byte for byte, including the 20 original Phase 3–5 images, Pareto chart and CFG overview. Their linked captions and dimensions were preserved.
- 53 tables matched unchanged. The Phase 2 images are in the original result sections, fit inside the margins without crop or aspect-ratio change, and retain one caption per image.
- The AI-use table and three release criteria remain in place. The final substantive paragraph is the unchanged production HOLD decision.
- Final DOCX SHA-256 `18e7259adea9b86ce4f47262e17f749b98421c5ee2129bdfc0bd803f5faeedd5`.

## Final Word polish

The table above now records the pages in the 95-page polished report. All 44 embedded images and captions match the prior report. The Phase 2 capture revisions and hashes are unchanged. See the [final layout audit](FINAL_REPORT_LAYOUT_AUDIT.md) for the revised report checksum and render checks.

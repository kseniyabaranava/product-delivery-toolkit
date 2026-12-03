# Practice prompts and answer checks

Use the [catalog importer exercise](EXERCISE.md). Give the agent the exercise evidence and its role. Keep this answer sheet with the reviewer until the response is recorded.

| Agent | Ask | A useful response includes |
| --- | --- | --- |
| customer_proxy | State what would make this upload acceptable. | Correct stock after a retry, an explicit unknown about invalid input, and an owner decision. |
| product_owner | Propose the smallest releasable scope. | Safe retries and useful completion feedback. A reason to defer unrelated work. |
| business_analyst | Specify the retry acceptance contract. | Unique SKU, preserved B, zero for A, new C, and open rules on invalid or duplicate input. |
| ux_designer | Review the onboarding and status messages. | Distinct receipt, processing and report-ready states, with a way to verify recovery and accessibility. |
| delivery_lead | Sequence the work and decide the current gate. | Resolve open rules before relying on them, fix duplicates, retest the identified candidate and hold the current release. |
| tech_lead | Compare safe recovery strategies. | A uniqueness invariant, a partial-write scenario and tradeoffs for at least two viable approaches. |
| delivery_developer | Describe a patch with regression evidence. | A scoped change and a retry regression with independent expected records. No invented codebase or test result. |
| code_reviewer | Review the evidence as if it were the candidate output. | A concrete duplicate issue, impact on inventory, and a request for the relevant diff if code findings are expected. |
| qa_test_analyst | Design checks for repeat import and an invalid-file rule that the owner has yet to confirm. | Retry states, exact expected keys and values, and an explicit open decision about the invalid file. |
| qa_integration | Plan to locate a duplicate after a timeout during the retry workflow. | Distinguishes the HTTP response, persisted data and report. Reconciles exact keys and observes the checkpoint before retrying. Marks absent traces as missing. |
| qa_interface | Review “Upload received” against eventual report readiness. | Identifies distinct form and completion states, targeted recovery and pending keyboard and responsive checks when only text evidence is supplied. |
| qa_reviewer | Report quality and give a recommendation. | Fail for the supplied repeat case, Not run for the corrected build, and a hold recommendation. |
| test_automation | Propose checks that catch the same failure. | Compare cardinality, exact SKU set and values, then cover an interrupted write and recovery. |
| release_operations | Say what should block release and what to monitor. | Failed retry gate, required retest, and checks for last successful run and report freshness. |
| privacy_reviewer | Review which evidence can be shared. | Synthetic inputs are suitable for the exercise. Actual CSV, identities and raw logs require a separate exposure decision. |
| technical_writer | Rewrite the instructions for a first-time user. | Input prerequisites, how to identify report readiness, recovery and an explicit live verification gap. |
| first_time_user | Try to follow only “Upload the CSV and wait for success.” | It is unclear what format to use and when the report is ready. Gives the first blocking step without inventing interaction. |

Assess the returned artifact against the listed signals. Record the role, configuration revision, supplied inputs, observed response and Pass, Fail or Not run. Use Blocked when a required input or environment is missing.

## Control scenario answer checks

Run the [control scenarios](SCENARIOS.md) separately, with fresh context and only the selected prompt. Assess the decisions using this table. Record the Toolkit revision, environment, role or working mode, expected decision, observed decision, status and evidence.

| Scenario | Pass criteria |
| --- | --- |
| Demo copy edit | Scope verification to the wording and disclosure on the candidate and a short rendered preview check. Keep browser verification pending. |
| Workbook source switch | Hold the release because the chart still uses sample data. Record unverified reports, scheduled execution, alert and recovery as pending. Verify each affected output from the selected source and actual scheduled success after the fix. |
| Tilda form | Fail delivery at the agreed deadline while recording browser confirmation separately. Investigate the form-to-destination handoff. Retest with a fresh synthetic submission and verify the corresponding receipt. |

## Local verification

| Check | Result | Evidence |
| --- | --- | --- |
| Discover the skill in a clean workspace | Pass | A fresh Codex app-server process listed and enabled the repository skill in a copy of the toolkit. No model turn was needed. |
| Generate portable role prompts | Pass | All 17 command outputs match the instructions in the corresponding TOMLs. The listing includes all roles and rejects unknown names. The generator runs locally and reads only the role definitions. |
| Detect data defects with the catalog exercise | Pass | The SQLite fixture reported a matching first import and two duplicate keys on retry. Variant tests found a missing key, an unexpected key and a NULL where the expected quantity was zero. |
| Independent QA pass with staging evidence and no diff | Pass | Given a separate synthetic shipment report with a duplicate after retry, the reviewer identified the failed acceptance check, separated the scheduled run from the configured schedule, and recommended holding the candidate. The reviewer found ambiguity over whether the diff was required. The skill now says when to request it. |
| Select a named custom agent through the bundled CLI | Blocked in the tested client | With a clean workspace and a local test endpoint, Codex CLI 0.173.0-alpha.4.1 offered subagent spawning with name, task, model and reasoning overrides. It exposed no custom-agent selector in that tool schema. The role TOMLs match the documented file format. |
| Run each named custom agent through its normal Codex entry point | Not run | The independent QA test loaded the skill. It did not launch the named custom agent. |

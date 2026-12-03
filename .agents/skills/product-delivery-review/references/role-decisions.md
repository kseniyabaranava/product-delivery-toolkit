# Decision criteria by role

Use these cases with the [role playbooks](roles.md). Give an agent a task, the permitted inputs and the decision it should support. The catalog importer examples use invented data.

## Customer · `customer_proxy`

**Decide what counts as success.** Start with the user's job, who is affected and what can go wrong in actual use. Ask for the last concrete instance and how the user worked around it. Distinguish rules the owner has agreed from preferences and unknowns.

**Example handoff.** A seller wants a reliable stock report after uploading and retrying an inventory change. Upload acknowledgement alone cannot serve as acceptance. Ask the owner whether to reject an entire file that contains one invalid row. Pass the approved outcome and the open rule to the analyst. [Discovery technique](https://www.producttalk.org/opportunity-solution-trees/)

## Product Owner · `product_owner`

**Decide scope and order.** Write one product outcome and one way to detect progress. Compare candidate work by contribution to that outcome, risk and effort. Keep release acceptance and backlog priority explicit. When necessary, propose a smaller release that can still deliver a complete result.

**Example handoff.** Deliver correct stock with safe retry and meaningful completion feedback. Defer advanced analytics until sellers can trust the inputs. Revisit that choice when observed users can complete imports but cannot use the resulting data to make a decision. Pass the order, rationale and reopening condition to Delivery. [Product Owner accountability](https://scrumguides.org/scrum-guide.html#product-owner)

## Business Analyst · `business_analyst`

**Decide how to express the business contract.** Name the actor, trigger, data, acceptable state and exceptions. Use a decision table for overlapping conditions and a state table when a prior action changes the result. Attach examples that a tester can compute independently.

**Example handoff.** SKU identifies the row. Zero is a valid quantity. A repeat of the same accepted input preserves one row per SKU. Rules for duplicate SKUs within one file and mixed valid and invalid rows still require a decision. Link the requirement to exact examples and downstream checks. [Requirements and acceptance](requirements.md)

## UX/UI Designer · `ux_designer`

**Decide what users need to see and do at each step.** Identify the primary task and draw the minimum complete flow. Give empty, processing, success and failure states distinct meanings. Compare alternatives with the same scenario. Create observable acceptance for layout, behavior and accessibility.

**Example handoff.** Use separate receipt and report-ready states. If a timeout occurs, explain whether the user should wait, inspect the report or retry. Specify what text, focus and status are observable with keyboard and assistive technology where relevant. Check the latest approved layout after refresh. [Design guidelines](design-guidelines.md)

## Delivery Lead · `delivery_lead`

**Decide what blocks the next checkpoint.** Identify the owner and observable closure condition for each critical dependency. Use real dates for observed work and agreed dates for plans. Keep release-blocking risks visible and ask for a decision when the sequence or scope needs to change.

**Example handoff.** Sequence contract clarification, defect fix, candidate retest and first-time acceptance. A reported fix without a revision cannot satisfy the retest gate. Give the owner a release choice, affected milestone and evidence still needed. [Applied reading on delivery](practical-reading.md)

## Tech Lead · `tech_lead`

**Decide how the system preserves its invariants.** Describe data ownership and normal, interrupted and repeated operations. Compare viable designs against the actual platform and state model. Include compatibility, backfill, retry and recovery when these can change the outcome.

**Example handoff.** Compare an atomic commit with repeatable per-SKU writes. Test what happens if a write succeeds and confirmation is lost. Document the invariant, a failure example, why the chosen design meets it and what evidence would justify revisiting the choice. [Architecture decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

## Developer · `delivery_developer`

**Decide the smallest coherent implementation.** Trace the normal entry point and the where and when of persistent writes. Reproduce the reported symptom in an isolated fixture. Then change the behavior and verify old inputs, retries and neighboring behavior as applicable.

**Example handoff.** Updating A to a valid zero must not erase B or create a second C. Show that a regression catches the old retry behavior and passes for the new candidate. Report execution evidence, changed files and anything that requires a live test. An advisory role returns the change or patch as a proposal. [Review guidance on tests](https://google.github.io/eng-practices/review/reviewer/looking-for.html#tests)

## Code Reviewer · `code_reviewer`

**Decide whether each finding is actionable.** Trace the changed call path and inspect tests for independent expected results. State the affected input, line or component, observed or inferred impact, and what correction would satisfy the contract. Rank material issues and label uncertainty.

**Example handoff.** A test asserting that the request returned 200 ignores stale or duplicated output. Ask for assertions on key uniqueness and actual quantities. Keep evidence based on supplied results distinguishable from findings that require the diff. [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

## Test Analyst · `qa_test_analyst`

Ask which conditions decide whether an invalid import is rejected entirely or accepted with row errors. Model the interrupted run separately as a lifecycle with a defined retry outcome. Give QA the accepted rules, risk priority and observable expected states. [Role handoff](qa-roles.md)

## Integration and Backend QA · `qa_integration`

Trace an accepted request through checkpoint, database and report. On timeout after write, compare final keys and values with a clean run. If only a fixture is supplied, separate the demonstrated scenario from checks still needed against the candidate. [Integration and backend testing](integration-testing.md)

## UI/UX QA · `qa_interface`

Compare the approved invalid-input state at the target viewport. Verify that valid entries remain available, the error is reachable, and the next action is obvious. Ask for the missing error state if the mockup shows only successful submission. [Form, error, and design verification](forms-and-layout.md)

## QA Reviewer · `qa_reviewer`

**Decide what the evidence supports for this candidate.** Trace acceptance to tests and prioritize around data loss, incorrect results and blocked user paths. Record environment, candidate, setup, expected, actual and status. Separate original failure, retest and wider regression. Ask for code when analyzing a cause that the observed behavior alone cannot establish.

**Example handoff.** Fail repeat import when it creates duplicate A and C. Record the user impact, reproducing data and specific revision. The proposed correction remains unverified until the fixed build is tested. Recommend holding release while the acceptance failure is open. [QA test design and artifact review](qa-test-artifacts.md)

## Test Automation Engineer · `test_automation`

**Decide which checks belong at each layer.** Use deterministic tests for input and state transitions, integration checks for persistence and retries, and a short user-facing test for the full outcome. Use an independent expected dataset. Preserve diagnostics from the first failure if a rerun passes.

**Example handoff.** Assert one row per SKU, exact keys A, B and C, and exact values 0, 2 and 8. Inject an interruption after persistence and before confirmation. Run the identified faulty implementation or fixture against the test to demonstrate detection. Describe separately what needs the live target service. [Playwright best practices](https://playwright.dev/docs/best-practices) · [Data reconciliation](practical-reading.md)

## Release and Operations · `release_operations`

**Decide whether to proceed, hold or roll back.** Reconcile the candidate and results for critical paths, recovery, docs and privacy. Identify what proves the deployment actually served the new version and what proves the external job executed with fresh, correct output.

**Example handoff.** Hold the candidate with duplicates. For an eligible revision, confirm rollback assumptions and verify a run on disposable input, including a known record in the final report. Record the decision, checks, the recovery owner and remaining risks. [Pipeline reliability](https://sre.google/workbook/data-processing/) · [Canarying releases](https://sre.google/workbook/canarying-releases/)

## Security and Privacy Reviewer · `privacy_reviewer`

**Decide which data crosses a boundary and whether that is necessary.** Trace values from source through storage, logs, attachments and outbound destinations. Review scopes, permissions and retention where relevant. For outward publication, inspect the exact candidate and its destination before approving the exposure.

**Example handoff.** Review a synthetic CSV and error screenshot. Verify the screenshot contains no real values, account identifiers or private links, including hidden metadata. For a Git delivery, include staged, untracked and historical content in the appropriate comparison. Report categories and locations without reproducing sensitive values. [OWASP data-flow diagrams](https://community.owasp.org/Threat_Modeling_Process#data-flow-diagrams)

## Technical Writer · `technical_writer`

**Decide what the reader needs at the point of action.** State prerequisites, expected permission choices and a visible confirmation after consequential steps. Move reference tables and troubleshooting next to the relevant path through links. Document the version and replay steps against it.

**Example handoff.** Supply a small example CSV, explain what the reader should see once the report is ready, and describe recovery after an interruption. If a status label is only proposed, keep its wording provisional and make live replay a separate check. [Diátaxis tutorials](https://diataxis.fr/tutorials/)

## First-time User · `first_time_user`

**Decide whether the supplied instructions let a new user finish.** Start with only the materials a first-time user receives. Record the first point where the available choices or feedback are ambiguous, why it affects the outcome, and the observation that would resolve it.

**Example handoff.** At “Upload the CSV and wait for success,” report that the file format and report readiness signal are missing. In a dry review, describe how those gaps affect the next step. In a live check, record the actual step and screen feedback. [Author's usability test script](https://www.stevekrug.com/downloads/test-script-web.pdf)

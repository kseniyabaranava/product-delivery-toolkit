# Test design and artifact review

Use this reference when preparing or reviewing QA evidence. The following rules are project guidance. Artsiom Rusau's public materials listed below provide related exercises and examples.

- Before implementation, derive checks from the agreed rules. For a stateful workflow cover the first successful action, retry, cancellation or failure, and recovery. Flag an ambiguous expected result for the owner.
- Choose a checklist for short, repeatable coverage and a test case when a reviewer needs exact setup, inputs or intermediate assertions. Include a result that can be observed independently.
- For a bug report, capture the smallest reliable sequence, build and environment, expected and actual results, impact, and sanitized evidence. Keep severity separate from scheduling priority.
- For a high-impact or ambiguous artifact, flag the need for a second reviewer to the parent. Ask that reviewer to follow the steps literally, identify missing preconditions and check that actual and expected behavior can be distinguished. A scoped review can proceed on the evidence available.
- For a fix, reproduce against the defective behavior where feasible, retest the candidate, then check neighboring cases. Record the test and bug links, evidence and residual risk.

For a costly or silent failure, record both the earliest check that could prevent it and the end-to-end observation that would reveal it. Link those checks and their results to the affected requirement and candidate. See [Cost of checking and cost of failure](project-management.md#plan-verify-and-learn-in-short-cycles).

For unit, integration, contract and end-to-end coverage decisions, see [Match the test to the observable risk](engineering-principles.md#match-the-test-to-the-observable-risk).

## Practice exercise

In a synthetic catalog importer, run the file twice. State the expected number of unique IDs, then verify both row count and the updated value for one existing ID. Write a bug report for a duplicate and hand it to another reviewer to reproduce from the report alone.

## Public material

- [Rusau's QA trainers](https://rusau.net/trainers) — practice reviewing test cases and situational exercises.
- [Functional testing syllabus](https://rusau.net/qa-from-scratch) — topics for checking test-design and documentation coverage.
- [Test documentation](https://www.youtube.com/watch?v=LIpXj68VVCo) and [review of checklists, test cases and defect reports](https://www.youtube.com/watch?v=mPhFSOU1XBY) — follow-up viewing. Reviewed Russian auto-captions for the test documentation lesson. Reviewed the Russian auto-captions for the subscriber-work review and applied selected examples below.
- [Interview with Artsiom Rusau](https://www.youtube.com/watch?v=D8FKmyGrb1E) — test design at 11:33 and drafting test documentation before implementation at 18:09. These chapter markers are from the published description. Audio transcription is pending.

## Requirements review and test selection

Based on selected sections of [Svyatoslav Kulikov's Software Testing — Base Course, 3rd edition](https://svyatoslav.biz/software_testing_book_download/).

- **Testing documentation and requirements.** Walk through the specification before implementation. Bring an example that forces a decision for each ambiguous rule. Record the question and agreed behavior rather than choosing an expected result on the owner's behalf.
- **Test design techniques.** Use a decision table when combinations of conditions drive the result. Use a state model when event order matters. Include failed and disallowed transitions with an observable result. Choose the simplest coverage that reveals the relevant risk.
- **Defect report and lifecycle.** Keep impact and urgency separate. Record the observed failure and version. Once a fix exists, perform a distinct retest before marking the defect verified.

Project example: given an interrupted import with a saved cursor, define what happens when the same batch arrives again. In the decision table include empty, repeated and corrected batches. In the state model include failure, restart and successful completion. Verify final IDs, values and cursor against the expected result.

## Seven principles as review decisions

Use these decisions when selecting tests or making a release recommendation. Apply them to the feature's actual risks.

| Principle | What the reviewer does |
| --- | --- |
| Testing can reveal defects | State exactly which behavior was observed, under which conditions. Report unchecked areas and residual risk. |
| Exhaustive testing is impractical | Cover high-impact cases, then select representative classes, boundary values and combinations. Explain omissions that affect the release decision. |
| Test early | Review examples and ambiguous expected results before implementation. Turn agreed behavior into acceptance checks. |
| Defects cluster | Use prior defects and change history to target hotspots. Keep a baseline smoke check across the rest of the flow. |
| Tests lose their ability to find new defects over time | Keep stable regressions and vary inputs, sequences, environments or exploratory charters when the product or its risks change. |
| Testing depends on context | Choose the depth and evidence based on the feature, failure consequences, and available environment. A mocked trigger and a real delivery prove different things. |
| A low defect count cannot prove product fitness | Check whether a first-time user can achieve the intended result. Treat successful setup with unusable output as a product problem. |

Example: a catalog import passed yesterday's happy path. A previous bug duplicated rows on retry. Keep that regression, add a scenario that interrupts the write, and check total rows, unique IDs and values after recovery. In release notes report the specific cases verified.

Source base: [Kulikov's Software Testing — Base Course](https://svyatoslav.biz/software_testing_book/), [ISTQB CTFL §1.3](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), and [Artsiom Rusau's seven-principles video](https://www.youtube.com/watch?v=rIcMoqU51iQ). Checked the relevant passages in a completed Russian MacWhisper transcription. For defect clustering start at 2:32, context dependence at 3:31, the risk of missing the user outcome at 3:58, and tests wearing out at 5:05. Use the original video to resolve transcription ambiguities.

## Practices from Rusau's test documentation lesson

Checked the selected passages in the completed Russian MacWhisper transcription. The examples below adapt the practices to a small product review.

- Before a structured run, agree on readiness and exit conditions. Record environment readiness, available requirements, the scope to execute, and how unresolved critical issues affect the decision. [Entry and exit criteria](https://www.youtube.com/watch?v=LIpXj68VVCo&t=454s)
- For a reproducible case, supply the data, setup, actions and expected results that another tester actually needs. Include cleanup only where it matters. [Test case fields](https://www.youtube.com/watch?v=LIpXj68VVCo&t=598s)
- When a defect is observed, record expected and actual outcomes separately, attach sanitized evidence, and identify the test environment. Keep the written report understandable without the attachment. Where an applicable requirement already exists, link it directly so another reviewer can verify the expected behavior. [Defect report fields](https://www.youtube.com/watch?v=LIpXj68VVCo&t=1140s) · [Linking a report to the requirement](https://www.youtube.com/watch?v=LIpXj68VVCo&t=1193s)
- Record severity as the impact of the failure. Treat priority as the urgency of addressing it given release timing, affected users and available workarounds. An annual report that cannot be generated can have high severity. Its priority depends in part on when users need it. Keep the reasoning with the issue. [Severity and priority](https://www.youtube.com/watch?v=LIpXj68VVCo&t=1273s)
- Use the requirement-to-check mapping to show coverage and identify cases with missing evidence. The test summary should let an owner see which version was assessed, defects and uncertainty that affect release, and the decision still required. [Traceability and test reporting](https://www.youtube.com/watch?v=LIpXj68VVCo&t=1845s)

## Review a worked test artifact

The following checks adapt examples from Rusau's subscriber-work review. The relevant passages were checked against the completed Russian MacWhisper transcription. Resolve any ambiguous wording with the original audio.

- **Reconcile findings before closing a test run.** In the opening example, a failed path had been observed and missed in the submitted defect list. Match each failed check or exploratory observation to a report, a confirmed duplicate or a documented reason to leave it open. For a rule with alternative ways to succeed, use separate checks for each materially different path. [Opening example and handoff](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=225s)
- **Make a short checklist item executable.** Include the scenario and acceptance signal when the reader cannot infer them from the section or linked requirement. “Invalid file” leaves the starting point and result open. “Upload a file with no SKU column and verify that the report is unchanged and the input error identifies the missing column” can be run by another tester. Link the item to its requirement where possible. [Checklist wording](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=1142s) · [Requirement IDs](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=1274s)
- **Name the outcome.** A title such as “Retry produces one inventory row per SKU” states the behavior being checked. Add the component when the case is read outside its suite. For any multi-step case, put the expected result where a tester can identify the first mismatch. Follow the team's agreed level of step detail. [Test case review](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=1774s)
- **Keep the trigger visible.** Move established setup into prerequisites, such as a signed-in test user and an existing import. Keep the action whose behavior is being evaluated, such as confirming the retry, in the steps. Verify that a second person can reproduce the problem from the state and steps. [Defect report review](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=2589s)
- **Make evidence quick to inspect.** Point to the affected region or timestamp and trim the recording to the relevant interaction. Check visible content, audio and metadata before sharing. The issue description should still identify the symptom and its consequences. [Attachment examples](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=3582s)
- **Consolidate demonstrated variants.** When several inputs show the same failure at the same validation point, record representative inputs together and state what ties them together. Keep separate cases visible when the cause is uncertain or the user impact differs. [Duplicate report discussion](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=3635s)
- **Keep the run result and the defect impact distinct.** A completed check that demonstrates the wrong result is Fail. A check you could not execute because a prerequisite, environment or candidate is unavailable is Blocked in this toolkit. A defect can block release while the check that found it is recorded as Fail. [Checklist status discussion](https://www.youtube.com/watch?v=mPhFSOU1XBY&t=2352s)

## Turn a regression into prevention

1. Reproduce the user-visible failure and record the affected requirement, candidate and environment. Distinguish the triggering event, the cause supported by evidence and any control that should have detected it sooner.
2. Verify the fix against the original scenario. Add coverage at the lowest layer that observes the failure and keep a user-visible check for critical flows. Assert persisted behavior, such as preserved keys and quantities after a retry. Avoid tying that check to a particular helper or call sequence unless the contract requires it.
3. Give follow-up work an owner, priority, tracker link and observable completion condition. “Add monitoring” becomes “alert in the test environment when a completed run leaves the output unchanged, with the run ID available to investigate.” Record the result on the actual candidate and state any remaining exposure.

[Software Engineering at Google, test behaviors and avoid overspecification](https://abseil.io/resources/swe-book/html/ch13.html#avoid_overspecification) · [The Site Reliability Workbook, chapter 10 on postmortems](https://sre.google/workbook/postmortem-culture/)

Use [QA role selection and handoff](qa-roles.md) to choose between scenario design, integration verification, interface verification, automation and independent review.

## Choose a test-design technique from the risk

| What determines the outcome | Technique | Example |
| --- | --- | --- |
| The input value falls inside or outside an accepted range | Equivalence classes and boundary analysis | Choose a representative per class and values adjacent to the accepted dates. State whether each end is inclusive and which time zone applies. |
| Several conditions determine one decision | Decision table | For token validity, quota availability and whether a previous run can resume, define the expected action for each feasible combination. Mark policy gaps for the owner. |
| The same action behaves differently after earlier events | State transitions | Cover starting an import, interruption, resumption and completion. Check prohibited transitions such as treating a partial write as a completed run. |
| Many independent configurations interact | Pairwise | Combine representative input types, schedule modes and report options. Add high-impact three-way combinations explicitly and exclude impossible rows. |

Start by trying to write the expected result from the requirement. If two reasonable interpretations produce different results, raise the question before coding or marking a test passed. Preserve the reported release's scope, environment, evidence and decision separately from the durable test strategy. [Test-design overview](https://www.youtube.com/watch?v=x-6g8Poybk8) · [Boundary analysis 2.0](https://www.youtube.com/watch?v=NQBi716WCOU&t=38s) · [State transitions](https://www.youtube.com/watch?v=e84cyz2HC24&t=122s) · [Pairwise](https://www.youtube.com/watch?v=-Lu27061BiY&t=170s) · [Requirements review](https://www.youtube.com/watch?v=Ct8mK-lFw1Q&t=560s) · [Strategy and report](https://www.youtube.com/watch?v=j06wnjHIeYU) · [Test process](https://www.youtube.com/watch?v=GF5eZEQ9GiM&t=787s)

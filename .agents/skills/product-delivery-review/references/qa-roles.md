# QA role selection and handoff

Choose the role by the current question. One person or agent can use multiple roles in order when the task needs them. Preserve an independent review when the release decision or a critical risk warrants it.

| Question | Role | Handoff |
| --- | --- | --- |
| Do the rules define a verifiable outcome, and where should we spend test time? | Test Analyst · `qa_test_analyst` | Risk-ranked scenarios, expected results and unanswered owner decisions. [Test-design techniques](qa-test-artifacts.md) |
| Does the operation reach the right external or stored state, including after a failure? | Integration & Backend QA · `qa_integration` | Boundary-level scenarios and observed or proposed checks for response, persistence and recovery. [Integration and backend testing](integration-testing.md) |
| Does the user see the intended state and have a usable route through errors? | UI/UX QA · `qa_interface` | State and viewport evidence, differences from the approved design, and gaps requiring interaction. [Form, error, and design verification](forms-and-layout.md) |
| How should we repeat this check reliably and detect the specific regression? | Test Automation Engineer · `test_automation` | Fixture, assertion, test layer, failure signal and CI placement. [Test-design and regression review](qa-test-artifacts.md) |
| What does the available evidence support for this revision? | QA Reviewer · `qa_reviewer` | Candidate-specific findings, retest status, remaining risk and release recommendation. The owner decides whether to release. [QA evidence and artifacts](qa-test-artifacts.md) |

## Worked handoff

For a synthetic import that times out after writing:

1. The Test Analyst specifies successful retry as one final record per key, preserving a valid zero. If the expected behavior for duplicate input is unknown, record the question and its owner.
2. Integration QA checks the checkpoint and persisted records before and after the retry. A successful response proves receipt only when durable completion is asynchronous.
3. UI/UX QA verifies the pending message, error or recovery control and final visible confirmation on the approved screen. If only a mockup is available, mark keyboard and real recovery checks as unexecuted.
4. Automation proposes a deterministic failure between persistence and acknowledgement and an assertion derived from the expected keys and values.
5. The QA Reviewer decides what the supplied evidence supports, using the exact candidate and distinguishing a failed check from an unexecuted retest.

Exploratory testing is a mode. Use it when the unknowns are more important than a fixed script. Define the question, target state, time box and evidence. Performance and security can justify specialist work when required by the product's risk and scope.

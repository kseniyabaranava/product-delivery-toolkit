# Requirements and acceptance

Use the approved brief, current behavior and examples to write requirements that someone else can implement and verify. Ask the owner about material ambiguities before treating an inferred rule as accepted.

## Write the contract

1. **Establish the outcome and scope.** Identify the actor, their objective, the business reason and what an accepted result looks like. Record the source of each decision and its owner.
2. **Capture the rules and the data.** Give each requirement a stable ID. Specify conditions and observable behavior. Add a glossary or a small mapping table when naming or data interpretation is likely to differ. For each important field, describe units, scale, time zone, allowable values, absence and what existing values may be replaced.
3. **Explore alternative paths.** Include permissions, empty input, partial input, duplicates, repeat operations, recovery and upgrades when relevant. Group combinations into a decision table when conditions interact. Use a state table when the same action can produce different results depending on progress or history.
4. **Review one requirement at a time and as a set.** Confirm that each rule is necessary, unambiguous, achievable and testable. Check that the set is consistent and covers relevant states. For a qualitative goal, record observable acceptance signals and obtain agreement before adding numerical thresholds.
5. **Trace the change.** Link requirement → implementation task → automated or manual checks → observed run. When changing a requirement, record the old and new behavior and identify affected data, checks, screenshots and instructions.

For further reading use chapters 11, 13, 17 and 29 of Wiegers and Beatty's third edition as a topic map and the IREB Foundation Level materials for requirements quality and work products. [Software Requirements, publisher contents](https://www.microsoftpressstore.com/store/software-requirements-9780735679641) · [IREB downloads](https://ireb.org/en/downloads/)

## Resolve consequential ambiguity

Separate observed behavior, an approved rule, and a proposed rule. For a conflict that affects scope or correctness, name the decision owner, frame the concrete alternatives and state how the acceptance examples differ. Continue on unaffected requirements. Give QA expected outcomes computed independently of the implementation, including empty versus zero and relevant boundary or state transitions.

## Example review

**IMP-02 · Safe retry.** After a successful retry of the same accepted input, the stock report shall contain one result per SKU and match the result of performing the import once. Priority and decision owner belong in the project record.

| Given | When | Then |
| --- | --- | --- |
| Catalog A=4, B=2 and accepted input A=0, C=8 | Import completes | A=0, B=2, C=8. Three rows and three unique IDs. |
| The same input has already completed | The user imports it again | The report still has A=0, B=2, C=8. |
| Records persisted and the client did not receive confirmation | The user retries the same accepted input | The report matches the completed case. A remains zero. |

**Still open.** Duplicate keys within the original file and mixed valid and invalid rows need explicit rules. Record the question, proposed options and who decides. A test may explore the current behavior before the decision, with the result marked as an observation.

**Handoff.** QA can verify the SKU and values independently of the importer. UX can design the retry and completion states from the same contract. Operations can monitor whether the report actually reflects the input after a run. Keep product metrics such as elapsed time separate if the stakeholder has yet to confirm an acceptance threshold.

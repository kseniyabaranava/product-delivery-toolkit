# Roles and workflow

| Decision | Start with | Evidence to provide |
| --- | --- | --- |
| What outcome should ship? | Product owner or analyst | Goal, agreed constraints and unanswered owner decisions |
| What is the smallest safe change? | Developer or code reviewer | Requirement, affected behavior and candidate diff if available |
| What would prove readiness? | QA reviewer or release operations | Candidate revision, requirements, observed checks and unresolved risks |
| Is the first-use path understandable? | First-time user or technical writer | The candidate instructions the reader will actually see |

Use one role when it can answer the decision. Request a separate reviewer when the change affects durable data, recovery or a release decision. Give that reviewer the original task and allowed evidence so they can form their own conclusion. The project owner decides what to ship.

For a copy-only change, compare approved wording with the rendered candidate. For a data-source switch, reconcile the source in each report and chart and check what the scheduled job actually completed. Use synthetic evidence for public examples.

[All 17 role decision guides](../../.agents/skills/product-delivery-review/references/role-decisions.md) · [Role worksheets](../../WORKSHEETS.md)

# Workbook cutover review

This exercise uses invented records, configuration excerpts, and logs. It draws on a public source-switch requirement from [Ring Data Sync](https://github.com/kseniyabaranava/ring-data-sync/issues/24).

## Brief

A workbook starts on Sample. After the first successful import from Connected, the daily table and chart should display the connected records. Repeating the import should leave the same set of date keys. Before enabling automatic refresh for general use, the owner wants evidence of a completed scheduled run. The workbook must stay usable if the import fails. The owner has yet to decide how long the workbook can remain stale before alerting the user.

| Date | Sample | Connected |
| --- | ---: | ---: |
| 2026-01-01 | 4 | 12 |
| 2026-01-02 | 6 | 18 |

## Candidate A

The first import and manual retry each recorded two rows and two distinct date keys. Daily showed 12 and 18. The chart showed 4 and 6. The configuration excerpt reads:

```text
daily_table = active_source
daily_chart = sample_range
```

The screen displayed “Sync complete” after import. There is no scheduled-run entry in the supplied log.

## Candidate B

Both the table and chart showed 12 and 18 on the same dates after the import and manual retry. Both executions recorded two rows and two distinct date keys. The candidate changes the chart configuration to `daily_chart = active_source`.

The scheduler is configured. The supplied log contains only manual runs. The packet has no evidence of an interrupted import, alert delivery, keyboard navigation or report behavior on a narrow screen. Setup copy says “Connect your account and wait for sync,” with no recovery instructions.

## Run a review

Open the Toolkit in Codex and use `$product-delivery-review`. Pick the role closest to your decision. In a fresh conversation, provide the brief, the candidate evidence and the matching task from the table. Use both candidates only when comparing revisions. For a portable prompt, run `python3 scripts/role-prompt.py --role qa_reviewer` from the Toolkit root and fill in the task and allowed evidence.

| Role | Task |
| --- | --- |
| `customer_proxy` | Describe what a user would accept after switching sources. |
| `product_owner` | Set the smallest releasable scope and identify decisions the owner still owes. |
| `business_analyst` | Write observable acceptance criteria for cutover, retries, and scheduled refresh. |
| `ux_designer` | Design feedback for import completion, report readiness, and stale data. |
| `delivery_lead` | Sequence the remaining work and name the evidence needed for release. |
| `tech_lead` | Identify the source-selection invariant and propose a recovery boundary. |
| `delivery_developer` | Propose the smallest corrective change and the verification it needs. |
| `code_reviewer` | Review the configuration change and cite the evidence supporting each finding. |
| `qa_test_analyst` | Design a test matrix for retry, source identity, and interrupted imports. |
| `qa_integration` | Trace the connection from import and storage to the report output. |
| `qa_interface` | Assess feedback and report state. State which interface checks still need execution. |
| `qa_reviewer` | Give a separate release recommendation for A and B. State what is proven and what is pending. |
| `test_automation` | Propose assertions that detect stale sources even when row counts match. |
| `release_operations` | Define the scheduled-run gate and identify what should be observed during rollout. |
| `privacy_reviewer` | Say which synthetic evidence is shareable and what to exclude from a real log or screenshot. |
| `technical_writer` | Rewrite setup and recovery instructions using the evidence supplied. |
| `first_time_user` | Identify the first step where you would need more information to proceed. |

Keep the review read-only. Cite the candidate and distinguish findings from checks that still need to run.

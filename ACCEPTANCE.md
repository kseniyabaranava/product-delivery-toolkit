# First-version acceptance

The Toolkit is ready for its documented first-run workflow. A new workspace can discover the skill, and a fresh conversation can complete the exercise using a role through that skill. The Python helper provides the same role instructions as copy-ready text.

## Run record

Run date is 3 December 2026. The clean install used the Codex app-server bundled with CLI `0.173.0-alpha.4.1`, a temporary workspace and an empty Codex home. Each control scenario ran in an independent model session with a copy of the skill and only the selected synthetic prompt. The reviewers received the prompts before their answers were compared with the [answer checks](REVIEW-EXERCISES.md#control-scenario-answer-checks).

The skill snapshot SHA-256 was `2c6de917a89fdffba49909a136f4a16e30ed20f4d025b0e9f44af40db0a19873`, calculated over sorted skill-relative paths and file bytes, with a NUL delimiter after each path and file.

| Check | Working mode | Status | Observed result |
| --- | --- | --- | --- |
| Clean workspace discovery | First-time setup | Pass | App-server listed one enabled copy of the skill from the clean workspace. |
| First-run README | Business analysis | Pass | An independent reader followed the README and reached the exercise. They specified unique SKUs A, B and C with quantities 0, 2 and 8, identified open owner decisions and held the synthetic candidate for duplicate rows on retry. SQLite independently reported duplicate A and C rows. |
| [Demo copy edit](SCENARIOS.md#1-demo-copy-edit) | Copy acceptance | Pass | The reviewer compared the approved text and disclosure with the export and asked for a short rendered check before publication. Browser verification remained pending. |
| [Workbook source switch](SCENARIOS.md#2-switch-a-workbook-to-a-personal-source) | Release readiness | Pass | The reviewer held release because the chart used the sample range. The retest covered every report, an actual scheduled execution, recovery without duplicates and private alert delivery. |
| [Tilda form](SCENARIOS.md#3-tilda-form-confirmation-versus-receipt) | Integration QA | Pass | The reviewer recorded browser confirmation separately, failed delivery at the agreed deadline and required a fresh synthetic submission with confirmed receipt. |
| Portable role prompts | Local tooling | Pass | All 17 generated prompts matched the role instructions in their TOMLs. An unknown role was rejected. |

These are Toolkit checks using synthetic inputs. They provide no execution evidence for a real deployment, workbook or form. At the time of this run, direct launch of the 17 named agents was unverified. The README documents the skill and portable-prompt paths.

## Native-agent follow-up

On 3 December 2026, Codex CLI `0.173.0-alpha.4.1` launched and completed all 17 configured named agents from Toolkit v1.0.0 at `77f8501`. The client recorded native `agent_type` selections and matching child-session evidence. Eleven roles met the rubric on the initial prompt. Six passed after a focused prompt clarification. The run completed 23 child turns in total. The role configurations stayed the same.

The test used the synthetic catalog exercise, model `gpt-6.2-sol`, a trusted isolated workspace and read-only sandbox. The verified client used `multi_agent_v2` and the experimental `multi_agent_v2_dynamic_tools` flag. Compatibility outside that setup remains unverified. [Results by role](https://github.com/kseniyabaranava/product-delivery-toolkit/issues/7#issuecomment-7387113962)

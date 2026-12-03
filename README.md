# Product Delivery Toolkit

A Codex toolkit for taking a small software product from discovery through release and operations. It includes a shared skill, role playbooks, independent reviewers, and a synthetic exercise.

## Start

Open this folder as a Codex workspace and start a new conversation. If you copy the toolkit, include the hidden `.agents` and `.codex` directories. Invoke `$product-delivery-review` with the task, intended outcome and permitted artifacts. Name a role when it matters to the task. The skill tailors the checks and output to the project stage and risk.

For an independent pass, explicitly request the named agent listed in the [role playbooks](.agents/skills/product-delivery-review/references/roles.md). Give it the smallest sanitized input needed. If Codex says project-local configuration is disabled, inspect the role files and review the workspace trust setting before enabling it.

If your Codex client cannot select a named custom agent, use the same role through the skill in a new conversation with only the task and the allowed evidence. Check the client instructions for supported custom-agent controls. [Codex custom agent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)

For a first run, open the [catalog importer exercise](EXERCISE.md) and paste the prompt below. Expect a retry acceptance rule you can test and a list of decisions the owner still needs to make. Use the [decision guide for all 17 roles](.agents/skills/product-delivery-review/references/role-decisions.md) to choose the next role.

> Use $product-delivery-review as a business analyst. Review the synthetic importer brief. Use only its brief and evidence. Return the agreed rules, unresolved owner decisions and testable acceptance criteria. Flag any assumptions and keep the review read-only.

For a separate review, give the named agent or the new conversation the original brief, relevant evidence and expected output. Keep your prior conclusion out of the handoff so the reviewer can form an independent judgment.

With Python 3.11 or later, generate a copy-ready prompt from the same role configuration. Run this from the toolkit folder.

```sh
python3 scripts/role-prompt.py --list
python3 scripts/role-prompt.py --role qa_reviewer
```

The script prints text locally. When using the printed prompt, apply permissions in the host conversation and provide only evidence meant for that host.

For reviews, the agent configurations disable shell, apps, plugins and memories. Agent guidance and feature toggles supplement the parent session's permissions. When run independently, use a workspace containing only the intended review inputs. The release decision belongs to the project owner.

[Try the catalog importer exercise](EXERCISE.md) · [Portfolio case](CASE-STUDY.md) · [Project backlog](BACKLOG.md) · [Sources](SOURCES.md)

For project planning, backlog prioritization and risk, use the [project management playbook](.agents/skills/product-delivery-review/references/project-management.md).

For QA tasks, use the [QA role selection and handoff](.agents/skills/product-delivery-review/references/qa-roles.md).

Use the [role worksheets](WORKSHEETS.md) to record results and hand them to the next role.

Use the [practice prompts and answer checks](REVIEW-EXERCISES.md) or start with the three [control scenarios](SCENARIOS.md). See the [acceptance run](ACCEPTANCE.md) for the recorded verification and the supported first-run path.

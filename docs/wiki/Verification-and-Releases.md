# Verification and releases

Use the [control scenarios](../../SCENARIOS.md) to review a copy change, a source switch and a form delivery failure. Start each in a fresh conversation. Keep the [answer checks](../../REVIEW-EXERCISES.md#control-scenario-answer-checks) with the reviewer until the response is recorded.

Record the candidate revision, client, scenario, expected and actual results, status, evidence and remaining risk. Record a configured integration and an observed end-to-end outcome separately. Use the [acceptance record](../../ACCEPTANCE.md) and [release notes](https://github.com/kseniyabaranava/product-delivery-toolkit/releases) to see what was checked for each version.

## Compatibility

The first-version run verified clean-workspace discovery and all 17 portable prompts. The later native-agent run completed all 17 roles in Codex CLI `0.173.0-alpha.4.1` with `multi_agent_v2` and the experimental `multi_agent_v2_dynamic_tools` flag in a trusted, read-only test workspace. Eleven roles met the rubric on the first prompt and six passed after clarification.

Use a role through the skill or generate its prompt when your client lacks a named-role selector. The native run covers the documented configuration and synthetic catalog exercise. A live deployment or connected service needs its own evidence. [Native-agent follow-up](../../ACCEPTANCE.md#native-agent-follow-up)

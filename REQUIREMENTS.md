# Requirements and verification

## R1. Skill discovery and scope

A newcomer can discover the repository skill in a clean workspace. For a copy-only change, the skill asks for a small rendered check and records it as pending when there is no browser evidence. Verified by clean discovery and control scenario 1. [Run record](ACCEPTANCE.md#run-record)

## R2. Role access

Users can choose an advisory role through the skill and can generate a prompt for each of the 17 role definitions. The helper rejects unknown role names. All 17 generated prompts were checked against their definitions. A later run also confirmed direct launch and completion of each named agent in the documented Codex CLI configuration. [First-version run](ACCEPTANCE.md#run-record) · [Native-agent follow-up](ACCEPTANCE.md#native-agent-follow-up)

## R3. Evidence-based release decisions

The Toolkit distinguishes a successful technical operation from the user outcome. A report that reads the old source blocks a source switch. A form confirmation with no receipt at the agreed deadline fails delivery. Missing verification is identified explicitly. Verified through control scenarios 2 and 3. [Run record](ACCEPTANCE.md#run-record)

## R4. First run and synthetic example

A first-time reader follows the README and reaches the synthetic exercise without project history. The SQLite example reproduces a valid initial import and identifies duplicate keys on retry. Verified in a clean copy. [Exercise](EXERCISE.md) · [Run record](ACCEPTANCE.md#run-record)

## R5. Repeatable acceptance

Each control scenario supplies a standalone prompt, a separate rubric and a recorded first-version result. The record identifies the skill snapshot, environment and limits of the evidence. Verified by running the three scenarios in separate sessions and comparing their decisions with the rubric. [Scenarios](SCENARIOS.md) · [Rubric](REVIEW-EXERCISES.md#control-scenario-answer-checks) · [Run record](ACCEPTANCE.md#run-record)

## R6. Portfolio traceability and attribution

The case connects the problem, acceptance rule, review scenario and observed result. The backlog links each work item to its requirements and evidence. External references explain which practice was adapted. Portfolio examples use synthetic data. [Backlog](BACKLOG.md) · [Case](CASE-STUDY.md) · [Sources](SOURCES.md)

# Product Delivery Toolkit

## Why I built it

On a small project I often define the requirements, check the change and decide whether it is ready to ship. I wanted Codex to start with enough context to help make that decision, even in a fresh conversation. The amount of evidence should fit the risk. A copy edit needs a short preview check. Changing the data source needs proof that the reports and charts follow it.

## A bug that became a release check

In a spreadsheet sync project, the import could succeed while a chart still read sample data. I turned that failure into a release rule. Every affected report and chart must use the chosen source. The scheduled job also needs evidence of a completed run.

I wrote a synthetic version of the incident and gave it to an independent reviewer. The reviewer held the release because the chart used the old source, identified the unverified parts and proposed a retest covering all reports, an actual scheduled run and recovery without duplicate rows. [Requirement R3](REQUIREMENTS.md#r3-evidence-based-release-decisions) · [Scenario and result](ACCEPTANCE.md#run-record)

## What I built and verified

I packaged the workflow as a Codex skill with role guides, a prompt generator and a reproducible importer exercise. In a clean workspace, an independent reader followed the README and used the exercise to identify duplicate rows after a retry. Three separate reviews also matched the expected decisions for a copy edit, a data-source switch and a form delivery failure. [Backlog](BACKLOG.md) · [Acceptance run](ACCEPTANCE.md)

## What shaped the Toolkit

- I used IREB’s requirements guidance to describe observable outcomes, then linked each requirement in the Toolkit to a work item and its verification. [IREB CPRE materials](https://ireb.org/en/downloads)
- I adapted Superpowers’ completion check into a release question. What does the evidence prove for this specific candidate? The answer distinguishes a configured schedule from a completed execution and a browser confirmation from a received submission. [Verification Before Completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md)

[More sources and where they apply](SOURCES.md)

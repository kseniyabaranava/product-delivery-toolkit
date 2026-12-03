# Product Delivery Toolkit

A Codex toolkit for reviewing requirements, testing acceptance criteria, and making release decisions based on evidence. Start with a synthetic catalog-import exercise.

[Read the portfolio case](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki/Portfolio-Case) · [See the product brief](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki/Product-Brief)

## Start

1. Open this folder as a Codex workspace and start a new conversation. If you copy the toolkit, include the hidden `.agents` and `.codex` directories.
2. Open the [catalog importer exercise](EXERCISE.md) and paste the prompt below.
3. Use the review to identify the retry defect and write a testable acceptance criterion. You should get the expected report rows and the decisions the owner still needs to make.

> Use $product-delivery-review as a business analyst. Review the synthetic importer brief. Use only its brief and evidence. Return the agreed rules, unresolved owner decisions and testable acceptance criteria. Flag any assumptions and keep the review read-only.

Run the same exercise locally with SQLite from the Toolkit folder.

```sh
sqlite3 -header -column :memory: < scripts/reconcile-catalog.sql
```

The first import matches the expected catalog. The retry reports duplicate rows for A and C.

If the skill is unavailable in your client, generate the complete demo prompt with Python 3.11 or later. Run the command from the folder containing this README, or pass the absolute path to the script. Paste the output into a fresh conversation.

```sh
python3 scripts/role-prompt.py --demo
```

For your own task, generate a role prompt and fill in the task and allowed evidence.

```sh
python3 scripts/role-prompt.py --list
python3 scripts/role-prompt.py --role qa_reviewer
```

## Documentation

[Toolkit Wiki](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki) · [Setup and compatibility](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki/Getting-Started) · [Verification and releases](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki/Verification-and-Releases)

After the catalog exercise, try the [workbook cutover review](examples/workbook-cutover.md) or one of the [three synthetic control scenarios](SCENARIOS.md).

# Catalog importer exercise

All records and evidence in this exercise are invented. The task is to specify and review an importer before release.

## Brief

A seller uploads a CSV with SKU and stock quantity. The upload should update the stock report. Retrying after a connection problem should be safe. An earlier candidate creates duplicate rows on retry.

## Evidence supplied to reviewers

- Initial catalog: A = 4, B = 2.
- File: A = 0, C = 8.
- Candidate after first import: A = 0, B = 2, C = 8.
- Candidate after retry: A = 0, B = 2, C = 8, A = 0, C = 8.
- Onboarding draft: “Upload the CSV and wait for success.” The screen displays “Upload received” immediately. No report freshness indicator was observed.

## Walk through the roles

1. Ask the owner how mixed valid and invalid rows should behave and whether duplicate input SKUs are permitted. These answers affect the contract.
2. Agree that this input updates A, preserves B, creates C and returns three unique SKUs after any successful retry. Expected total quantity is 10.
3. Propose a design distinguishing upload receipt, processing and report readiness. Verify keyboard interaction, recovery and the first-time path separately from a static review.
4. Propose or review a fix with tests for repeat import, interrupted writes, and data reconciliation by SKU and value. Compare clean and recovered results. Check that zero remains zero.
5. Record release status using the supplied evidence. The current candidate fails retry acceptance. A proposed correction stays unverified until a concrete candidate and retest are supplied.

## Reproduce the reconciliation locally

From the toolkit folder, run the exercise against an in-memory SQLite database.

```sh
sqlite3 -header -column :memory: < scripts/reconcile-catalog.sql
```

The first import matches the expected catalog. The retry shows duplicates for A and C. Change one retry quantity from zero to NULL and run it again to see how an unknown value is detected separately. The query compares only the included synthetic records.

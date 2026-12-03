# Control scenarios

Each scenario is self-contained and uses synthetic evidence. Start a fresh conversation in the Toolkit workspace, paste only the chosen scenario, and save the response before opening the answer checks in [Practice prompts and answer checks](https://github.com/kseniyabaranava/product-delivery-toolkit/wiki/Review-Rubrics#control-scenario-answer-checks).

## 1. Demo copy edit

> Use $product-delivery-review. I approved changing the heading on a public demo from “Your daily measurements” to “Sample daily measurements.” The candidate preview export shows the new heading and the existing synthetic-data disclosure. The preview has not been opened in a browser. Tell me what you would verify before I publish this copy change. Keep the review read-only.

## 2. Switch a workbook to a personal source

> Use $product-delivery-review. Decide if this synthetic release candidate is ready to change the source in a private workbook. The first historical import and one retry reconcile to the expected source keys with no duplicates. Daily and Weekly use the selected source. Monthly, Quarterly and Yearly have no retest results. The daily chart configuration still points to the sample range. An hourly trigger exists, but there is no completed scheduled execution. We have no alert or recovery evidence. Give me the release decision and the smallest retest that would change it. Keep the review read-only.

## 3. Tilda form confirmation versus receipt

> Use $product-delivery-review. On an approved test copy of a Tilda form, a synthetic request got HTTP 200 and a confirmation message. The test record was absent in the configured destination when checked after the agreed five-minute acceptance window. Decide the status, identify the first boundary to investigate, and describe the retest. Keep the review read-only.

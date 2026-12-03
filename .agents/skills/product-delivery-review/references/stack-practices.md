# Practices for the project's actual stack

Identify the runtime, manifest or deploy configuration, existing test command and affected external service from the project. Apply the relevant sections below. Check provider contracts and quota limits when they affect the change. Base upgrades on a verified requirement and compatibility with the deployed runtime.

## Google Apps Script V8, Sheets and Oura

- Keep normalization, date handling, deduplication and aggregation in functions that can run with fixed inputs. Keep Sheets, HTTP, OAuth, email and triggers at the edges. Apps Script V8 has its own runtime APIs. Check that code running there uses supported APIs, even when its logic runs successfully in Node tests. [Apps Script V8](https://developers.google.com/apps-script/guides/v8-runtime)
- Read and write ranges in batches. Update the owned data cells and preserve the approved column widths, row heights, header rotation, formatting rules and chart layout. Make the effective timezone explicit for date keys. Preserve the difference between a missing measurement and a measured zero. [Apps Script best practices](https://developers.google.com/apps-script/guides/support/best-practices)
- Treat the first historical import, daily incremental sync and periodic reconciliation as distinct operations. Request bounded date windows and follow pagination where the endpoint supports it. Record progress after a window is durably written. Protect shared writes and checkpoint updates with a lock scoped to the shared state. Flush pending Sheets changes before releasing the spreadsheet lock where applicable. Make replay after a partial failure safe with a stable record key. Check continued progress against actual Apps Script quotas. [Oura API](https://cloud.ouraring.com/docs) · [Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas) · [Lock](https://developers.google.com/apps-script/reference/lock/lock)
- Review OAuth scopes against the endpoints used, keep token storage, cache and lock scopes aligned, and omit credentials and personal payloads from logs. Keep sandbox and personal credentials and data paths separate. A source change needs evidence that every derived report and chart reads the selected source. [Oura authentication](https://cloud.ouraring.com/docs/authentication) · [Apps Script OAuth2 library](https://github.com/googleworkspace/apps-script-oauth2)
- Test trigger setup for repeatability and verify an actual scheduled execution under the account that created it with the sheet closed. In a disposable or explicitly authorized sheet, check updated data, report layout and chart sources after the second run, partial failure and recovery as applicable. Verify error email delivery to an approved private destination when the change affects alerts. [Installable triggers](https://developers.google.com/apps-script/guides/triggers/installable)

## Node.js tests, GitHub Actions and Pages

- Run the repository's existing `node:test` suite on the supported Node version used in CI. Use fixed dates and synthetic fixtures to check real outputs, including partial responses and duplicate imports. Exercise Google permissions, the Apps Script scheduler and Sheets rendering on the platform itself when they are affected. [Node.js test runner](https://nodejs.org/api/test.html)
- Give CI jobs only the token permissions they use and pin external actions to reviewed full commit SHAs. Keep untrusted pull-request code away from jobs with write permission or secrets. Pass untrusted metadata as data instead of interpolating it into shell code. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- For a Pages change, verify the deployed URL, policy links and asset paths at the repository subpath where applicable. Before publication, inspect the exact diff, included files and history, or screenshot content and metadata, against the specific destination. Use synthetic evidence for public examples. [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## Python utilities and CSV

- Keep parsing and transformation testable independently of filesystem writes. For CSV, use the standard library with `newline=""`, explicit encoding and the expected header and dialect. Report malformed records in a way that avoids logging private row contents. Test representative fixtures, including quoted separators, unexpected headers, blank values, duplicates and repeat runs. Use the existing test runner and temporary directories for file tests. [Python CSV](https://docs.python.org/3/library/csv.html) · [Python unittest](https://docs.python.org/3/library/unittest.html)

## Tilda, HTML, CSS and browser JavaScript

- Scope CSS and JS to the affected block or page. Initialize once the relevant element is ready. Handle delayed blocks through a documented lifecycle hook when available, and handle missing elements safely. Test the actual published page when checking the deployed result. [Tilda custom code](https://help.tilda.cc/html) · [DOMContentLoaded](https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event)
- For forms, test keyboard access and validation, visible success and failure states, and delivery to the configured destination using an approved test route and synthetic input. Record browser success, analytics events and receipt in the destination as distinct observations. [Tilda forms](https://help.tilda.cc/forms)

## TypeScript for JavaScript projects

- Consider TypeScript when shared data shapes, several consumers or frequent refactors make contract mistakes expensive. In existing JavaScript, try JSDoc with `// @ts-check` on a few error-prone modules first. For newly typed code, enable `strict` and use the project's type-check command in CI. Use `tsc --noEmit` when type checking is separate from the build. Confirm that the release still produces JavaScript compatible with the target runtime, especially for Apps Script V8 or Tilda. [TSConfig](https://www.typescriptlang.org/tsconfig/) · [TypeScript in JavaScript](https://www.typescriptlang.org/docs/handbook/type-checking-javascript-files.html)
- Treat unvalidated API payloads as `unknown`. Parse and narrow them at the service boundary before passing data to report logic. For an Oura-style adapter, test omitted, null and zero values and a field of the wrong type. A successful type check covers static consistency. Runtime fixtures cover how external inputs are handled. [TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)

## Playwright for browser acceptance tests

- Start with one high-value flow on a test environment, such as a Tilda form showing validation and then confirming a synthetic submission. Verify receipt in the approved destination separately when delivery is part of acceptance. Prefer locators by role or label, isolated browser state and retrying assertions for visible outcomes. Use fixed fixtures for third-party responses that the project does not control. [Playwright best practices](https://playwright.dev/docs/best-practices)
- Preserve failure evidence, for example a trace on the first retry in CI using synthetic accounts and fixtures. Record a pass on retry as flaky and investigate the first failure. Treat traces as potentially sensitive because they can include page and network data. [Playwright retries](https://playwright.dev/docs/test-retries) · [Trace Viewer](https://playwright.dev/docs/trace-viewer)

## Choose evidence for the change

| Change | Evidence to collect |
| --- | --- |
| Historical sync stops between windows | Restart from the last committed point after a synthetic interruption. Compare available source dates, unique rows, freshness and report totals with expected results. |
| A report layout is regenerated | Compare the affected tab with the latest approved layout after the first build and a repeat sync. Inspect the chart and header rotation in Sheets. |
| Tilda form changes | Submit a synthetic request on an approved test path and correlate the visible result with a test record at the destination. |
| CSV importer changes | Run a fixed fixture twice in a temporary directory, including a malformed row. Assert the exact results and the error status. |

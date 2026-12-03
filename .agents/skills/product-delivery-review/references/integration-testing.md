# Integration and backend testing

Use when a workflow crosses a service, data store, scheduler or message boundary. Start with the approved behavior and show the actual effect that proves success.

For API semantics, persistence invariants, retries, and evidence by test layer, see [Code design, backend contracts and test evidence](engineering-principles.md#make-backend-outcomes-explicit).

## Plan the checks by boundary

1. **Map the request and its effect.** Mark the caller, interface, data store, and user-visible output. Choose a safe environment and synthetic keys. Record the approved method, required inputs, response shape, error behavior, and the persisted change. [Client–server architecture](https://www.youtube.com/watch?v=00z-6hyIvG0) · [HTTP request and response](https://www.youtube.com/watch?v=OA3jExxIkew&t=345s)
2. **Check the response and the outcome.** Assert status, fields and values that matter to the caller. For mutations, check the resulting data and what the user sees. Compare a clean response with invalid input, insufficient permission, and a dependency failure as the contract requires. Keep request chains and environment configuration explicit so a test can explain which step failed. [REST API practice](https://www.youtube.com/watch?v=hc8r0P7mQWQ&t=3285s)
3. **Choose the cheapest layer that proves each claim.** Isolate business rules in unit tests. Verify serialization, persistence and recovery at the relevant integration boundary. Keep a short end-to-end check for the user outcome. A mock proves how the consumer reacts to that response. Verify provider compatibility separately against a contract or an available test instance. [Testing levels](https://www.youtube.com/watch?v=PpJC5WQ1XS8) · [Pact on HTTP and message contracts](https://docs.pact.io/)
4. **Make failures diagnosable.** Compare browser Network and Console with the service log, using time, an operation ID and the synthetic key where possible. Record the edge that first diverged. Inspect state with a read-only query where authorized. Compare key sets, multiplicity and field values. An equal count can hide one missing and one unexpected record. Keep credentials and unrelated records out of evidence. [DevTools Network](https://www.youtube.com/watch?v=a3vRm9neKhs&t=660s) · [Server logs](https://www.youtube.com/watch?v=pAF1a_2a_6s&t=249s) · [SQL SELECT](https://www.youtube.com/watch?v=4uyxTMh0g4E&t=966s) · [SQL JOIN](https://www.youtube.com/watch?v=e-kPUCAkZyU)

## Recovery cases for a reversible test fixture

| Injected condition | Independent observation |
| --- | --- |
| Timeout before the downstream write | Check the actual state before retrying. The retry reaches the expected final key set. |
| Timeout after the write and before confirmation | Repeating the operation leaves one row per key and the intended values. The user eventually sees the confirmed result. |
| Job state and acknowledgement persist separately | Exercise a failure after the data commit and before job completion, then a failure after job completion and before acknowledgement. Check durable rows, eventual job state and the promised notification or visible result independently. |
| Dependency rate limit or short outage | Verify bounded retry behavior, delay and final status under the integration contract. Confirm that a permanent error terminates and surfaces an actionable result. |
| Retry limit reached in one of several background workflows | Verify which trigger stops, which checkpoint is retained, whether other workflows continue independently, and what action resumes the stopped workflow. Mark undocumented recovery behavior as unknown. |
| Duplicate or late webhook event, where used | Replay a synthetic event. Check deduplication and the final state against the provider's rules for event order and redelivery. |
| Valid empty result or incomplete page, where used | Verify pagination or checkpoint progress and how an empty page is interpreted. Check that the run does not erase existing data unless the contract calls for that action. |

Use a controlled delay or test double for deterministic failure timing. Verify persisted data after recovery. Keep external sandbox checks separate from repeatable CI assertions. [AWS on retry safety and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [Stripe's documented delivery behaviors](https://docs.stripe.com/webhooks#event-delivery-behaviors)

## Diagnose scheduled syncs

- Correlate scheduler executions, sync logs and published output by a generated run ID and timestamps. Record trigger or manual mode, stage, outcome, duration, processed and written counts, checkpoint progress, and a safe error category where applicable. Keep the last attempt and last successful refresh distinct. Show only operational timestamps and status to workbook users. Keep payloads, tokens, account identifiers and personal record dates out of telemetry and alert text. [Apps Script logging](https://developers.google.com/apps-script/guides/logging)
- Distinguish a missing scheduled execution from an upstream failure, a valid response with no new records, a failed write and a report refresh failure. Check scheduler execution history before diagnosing a missed run. A valid empty response confirms the upstream check ran. It does not establish that new data arrived or that the reports refreshed.
- For a Sheets sync, confirm writes and the affected report or chart source before reporting refresh success. With synthetic data, exercise a missed run, an empty response and a failure after writing source rows. Verify that a subsequent scheduled run catches up without duplicates, the rendered report reaches the expected state, and an alert, if configured, reaches the approved private test destination.

## Contract tests and end-to-end coverage

Use the consumer's actual expectations to choose the interaction examples, and verify those same interactions against the provider. A static schema states what is permitted. Examples make the parts relied on by consumers observable. Keep a small end-to-end check for outcomes that cross multiple runtime boundaries, especially actual configuration, persistence and the final user result. If you own only the consumer of a vendor API, test representative fixtures locally and verify safe representative behavior in a vendor-provided test environment where available. [Pact series, parts 1–4](https://www.youtube.com/playlist?list=PLwy9Bnco-IpfZ72VQ7hce8GicVZs7nm0i) · [Pact Docs](https://docs.pact.io/)

### OpenAPI and JSON Schema

- For an HTTP API the project owns and shares with other consumers, use a versioned OpenAPI description for operations, inputs, responses and errors. For an independently shared payload shape, JSON Schema can describe the data on its own. Use a schema dialect supported by the selected tooling. In CI, validate the contract and check representative actual responses against it. Review changes to required fields, types and allowed values for consumer compatibility. [OpenAPI](https://spec.openapis.org/oas/latest.html) · [JSON Schema object validation](https://json-schema.org/understanding-json-schema/reference/object)
- For a vendor consumer such as Oura, validate the fields the adapter uses at runtime and keep synthetic fixtures for missing required fields, omitted optional fields, nulls, invalid types and legitimate zero values. Accept unknown fields when the consumer can safely ignore them. Verify expected reject or skip behavior, and assert that invalid input does not silently overwrite valid output.

If the project needs Postman collection execution, keep test inputs and expected results versioned and pass environment values independently. Rusau's public REST course syllabus maps chaining, mocks and Newman. His GraphQL syllabus maps schema and contract checks. Select a GraphQL-specific exercise only for a GraphQL surface. [REST syllabus](https://learn.rusau.net/catalog/rest-api-postman-greciya) · [GraphQL syllabus](https://rusau.net/graph-ql)

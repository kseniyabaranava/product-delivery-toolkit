# Standards and protocol references

Select by product surface, contract and risk. Record the document and edition, relevant section, applicability, project rule, and evidence. Use the actual normative text before claiming conformance. The ISO entries below are references to public catalog descriptions.

| When | Reference | What to check |
| --- | --- | --- |
| Requirements and acceptance | [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Baseline, ownership, traceability and verifiable requirements. |
| Product quality requirements | [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Select relevant quality attributes and define measurable acceptance, for example recovery time or data integrity. |
| UX research and design | [ISO 9241-210:2019](https://www.iso.org/standard/77520.html) | User context, iterative design and evaluation against user needs. |
| Test process | [ISO/IEC/IEEE 29119-2:2021](https://www.iso.org/standard/79428.html) | Plan, design, execute and record tests, defects and completion evidence proportionate to risk. |
| Public web accessibility | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Choose the applicable conformance target and verify its criteria with manual and automated evidence as appropriate. |
| HTTP integration | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) | Methods, status semantics and idempotency before implementing retries. |
| Owned HTTP API with structured errors | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) | Stable problem details and safe error payloads. For third-party APIs use their published error contract. |
| OAuth integration | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) | Review redirect, token and authorization-flow protections against the client type and provider contract. |
| Writing a protocol specification | [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html) | Use normative keywords deliberately and define how they are interpreted. Ordinary product requirements can use plain testable language. |

Example: a catalog import returns HTTP 503 after a write. Use the HTTP reference to check retry semantics and the product's own contract to define deduplication. Verify the resulting catalog after recovery.

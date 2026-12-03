# Working templates by role

Fill only fields relevant to the task. Mark unsupported claims as assumptions or missing evidence. Use the same candidate identifier across handoffs.

| Role | Copy-ready fields |
| --- | --- |
| Customer | Problem · affected user · successful outcome · constraint · decision needed |
| Product Owner | Goal · evidence · riskiest assumption · included scope · deferred item and reason · success signal |
| Business Analyst | Requirement ID · actor and condition · observable rule · boundary · acceptance example · open decision · source |
| UX/UI Designer | Screen and state · user task · observed friction · consequence · proposed change · viewport and verification |
| Delivery Lead | Milestone · dependency · owner · exit criterion · risk · next decision |
| Tech Lead | Decision · alternatives · trade-off · invariants · failure path · migration and recovery · verification |
| Developer | Task and revision · affected behavior · change · test evidence · compatibility impact |
| Code Reviewer | File and behavior · triggering input · concrete consequence · correction · remaining uncertainty |
| Test Analyst | Requirement and risk · technique · conditions · expected outcome · open owner decision |
| Integration & Backend QA | Boundary · contract · injected fault · observed response · persisted result · next check |
| UI/UX QA | Mockup revision · viewport and state · expected feedback and focus · actual · retest |
| QA Engineer | Requirement and risk · test data · expected · actual · revision and environment · status · evidence · retest |
| Test Automation Engineer | Failure reproduced · test layer · independent expected result · fixtures · assertions · CI placement · live gaps |
| Release / Operations | Revision · gates · observed execution · fresh data or last processed record · rollback · owner decision |
| Security & Privacy Reviewer | Data item · source and destination · access · storage and logs · observation · remediation · verification |
| Technical Writer | Reader · prerequisite · action · visible confirmation · recovery · version · live replay status |
| First-time User | Starting information · step · first ambiguity · expected feedback · what was actually observed |

## Completed example

**Requirement IMP-02.** A repeat submission of the same accepted input preserves one inventory record per SKU and leaves the same end state.

**QA result.** After retry, the supplied candidate shows five records where three are expected. SKUs A and C occur twice. The sum alone can be misleading if the duplicated value is zero. Status is Fail for the supplied candidate. The fixed build and retest are Not run.

**Release recommendation.** Hold this candidate. After the fix, repeat the same input and compare SKU sets, cardinality and values. Then exercise recovery after an interrupted write and verify the resulting report.

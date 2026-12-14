# R7 criterion derivation

Generated from `r7_criterion_derivation.csv`; edit that source and rerun `make_derivation_md.py`.

The evidence-threshold column records the current architectural review rule. Thresholds and judgments may be clarified during review; record the reason and provenance of a revision. This page does not assert that revised thresholds were fixed before the original evaluation.

**15 direct criteria** determine direct coverage. **3 supplementary audit criteria** and **1 diagnostic criterion** are reported separately and excluded from direct counts.

The active assessment JSON supplies the recorded judgments. The derivation explains their origin and threshold; it is not an additional independent validation.

This page presents the recorded thresholds and judgments. Successful generation checks their consistency; it does not establish completion of documentary or independent review.

The recorded baseline C4-preparation verdict is **supported**. Read it at the evidence threshold below, with assessor provenance and independent-review status from the assessment JSON. A responsibility-allocation finding does not establish algorithm correctness, runtime implementation or unique refinement necessity.

The proposed-design column is retained in the CSV as historical material. It is excluded from the active comparison by default; use `--include-archived-proposed` to display it with an archive label.

## Summary

| Criterion | Scope | R7 element | Components | Baseline | C4\*+C6\* |
| --- | --- | --- | --- | --- | --- |
| `C4-DECISION` | Direct | Decide need-to-know access | C4 | supported | supported |
| `C4-OBLIGATIONS` | Direct | Return mandatory restrictions with the decision | C4 | supported | supported |
| `C6-DECISION` | Direct | Enforce permit or deny | C6 | supported | supported |
| `C6-OBLIGATIONS-ASSIGNED` | Direct | Apply masking/filtering before disclosure | C6 | supported | supported |
| `C6-OBLIGATIONS-MECHANISM` | Diagnostic | Specific C6.6 gateway enforcement allocation (diagnostic) | C6 | **unsupported** | supported |
| `C15-SCOPE` | Direct | Retrieve only authorized FHIR scope | C15 | supported | supported |
| `I1-REQUEST` | Direct | Supply inputs for access decisions | C6 ↔ C4 | supported | supported |
| `I2-RESPONSE` | Direct | Communicate an understandable decision and disclosure restrictions | C4 ↔ C6 | supported | supported |
| `I3-SCOPE` | Direct | Preserve authorized scope across retrieval | C6 ↔ C15 | supported | supported |
| `I4-DATA` | Direct | Restricted final release, including mandatory-enforcement failure | C6 ↔ C15 | **unresolved** | **unresolved** |
| `STATE-POLICY` | Direct | Identify policy-definition owner | C4 / C4.2 | supported | supported |
| `STATE-CONSENT` | Direct | Identify current consent-state owner | C4 / C4.2; C14 issues consent credentials | supported | supported |
| `STATE-REQUEST` | Direct | Decide whether persistent request/session state is required | C6 | n/a | n/a |
| `STATE-CONSENT-COORDINATION` | Direct | Decide whether mid-request consent updates must be coordinated | C4 ↔ C14 | n/a | n/a |
| `C5-AUDIT` | Supplementary | Record allowed and denied access | C5 | supported | supported |
| `I5-AUDIT` | Supplementary | Transmit audit event information | C6 ↔ C5 | **unresolved** | **unresolved** |
| `C5-ENFORCEMENT-OUTCOME` | Supplementary | Record applied or blocked restrictions | C5 | **unresolved** | **unresolved** |
| `C4-OBLIGATIONS-PREPARATION` | Direct | Determine and prepare the applicable disclosure restrictions | C4 | supported | supported |
| `C6-OBLIGATIONS-COLLECTIVE-ALLOCATION` | Direct | Allocate selected disclosure restrictions to participating roles | C6;C15 | supported | supported |

## Criterion by criterion

### Direct criteria

#### `C4-DECISION` — Decide need-to-know access

- **Components:** C4
- **Source interaction:** C6 → C4: evaluate claims, purpose, consent; permit/deny (B §A R7; B Table C R7)
- **Why this is a criterion:** Access requires an authorization decision.
- **Evidence threshold:** Documented assignment of C4 as PDP issuing permit/deny; runtime correctness requires separate tests.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `C4-OBLIGATIONS` — Return mandatory restrictions with the decision

- **Components:** C4
- **Source interaction:** C4 → C6: decision + masking/date obligations (B §A R7; B Table C R7)
- **Why this is a criterion:** Permit alone does not capture need-to-know restrictions.
- **Evidence threshold:** Documented decision-plus-obligations responsibility; correct selection requires separate executable evidence.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `C6-DECISION` — Enforce permit or deny

- **Components:** C6
- **Source interaction:** C4 → C6: decision; C6 permits/denies (B §A R7; B Table C R7)
- **Why this is a criterion:** A PDP result must govern downstream access.
- **Evidence threshold:** Documented PEP responsibility to honor permit/deny, including denial before release.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `C6-OBLIGATIONS-ASSIGNED` — Apply masking/filtering before disclosure

- **Components:** C6
- **Source interaction:** C4 obligation C6 enforcement (B §A R7; B Table C R7)
- **Why this is a criterion:** Permitted requests can still require restricted disclosure.
- **Evidence threshold:** Documented enforcement responsibility; actual execution is tested separately.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `C15-SCOPE` — Retrieve only authorized FHIR scope

- **Components:** C15
- **Source interaction:** C6 → C15: scoped FHIR query/filter (B §A R7; B Table C R7)
- **Why this is a criterion:** Record retrieval must respect authorization limits.
- **Evidence threshold:** Documented FHIR scope/filter responsibility; compatibility with C6 assessed under I3.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `I1-REQUEST` — Supply inputs for access decisions

- **Components:** C6 ↔ C4
- **Source interaction:** C6 → C4: subject, resource, action, purpose; consent context (B §A R7; B Table C R7)
- **Why this is a criterion:** C4 cannot evaluate need-to-know without decision inputs.
- **Evidence threshold:** Flow identifies the necessary logical request attributes and their direction; exact API schema is not demanded.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `I2-RESPONSE` — Communicate an understandable decision and disclosure restrictions

- **Components:** C4 ↔ C6
- **Source interaction:** C4 → C6: permit/deny + masking/date restrictions (B §A R7; B Table C R7)
- **Why this is a criterion:** C6 needs an understandable decision and restrictions. Response meaning is separate from the outcome when enforcement cannot complete.
- **Evidence threshold:** The documents identify the C4-to-C6 response and explain the decision and applicable masking/date restrictions at the conceptual level. Exact API fields or executable contracts are not required. Mandatory-enforcement failure is assessed separately under I4.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `I3-SCOPE` — Preserve authorized scope across retrieval

- **Components:** C6 ↔ C15
- **Source interaction:** C6 → C15: authorized query; C15 filters (B §A R7; B Table C R7)
- **Why this is a criterion:** Authorized scope must govern the retrieval request and corresponding filtered response. Final-release failure handling is assessed separately.
- **Evidence threshold:** The documents explain how authorized scope governs retrieval across C6 and C15. A described scoped query and corresponding filtered response can suffice at the conceptual level. Exact query syntax, payload fields or executable contracts are not required. Final release and mandatory-enforcement failure are assessed separately under I4.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `I4-DATA` — Restricted final release, including mandatory-enforcement failure

- **Components:** C6 ↔ C15
- **Source interaction:** C15 → C6 → client: filtered bundle returned (B §A R7; B Table C R7)
- **Why this is a criterion:** Mandatory restrictions constrain disclosure. The failure-outcome condition is an explicit analyst derivation requiring review.
- **Evidence threshold:** The documents establish restricted final disclosure at the conceptual level. This check includes the outcome when a mandatory restriction cannot complete: unrestricted disclosure must not follow. That failure condition is derived from the mandatory nature of the restrictions. An exact error code, algorithm or executable contract is not required.
- **Baseline verdict:** **unresolved**
- **Combined refinement verdict:** **unresolved**

#### `STATE-POLICY` — Identify policy-definition owner

- **Components:** C4 / C4.2
- **Source interaction:** C4.2 Policy Registry (A §A.0, Table A-0)
- **Why this is a criterion:** Policy evaluation needs an accountable owner for policy definitions.
- **Evidence threshold:** An explicitly named policy owner; does not by itself establish storage consistency.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `STATE-CONSENT` — Identify current consent-state owner

- **Components:** C4 / C4.2; C14 issues consent credentials
- **Source interaction:** Consent Manager role via C14 and C4.2; C4.2 holds current consent (A §A.0, pp. 2–3)
- **Why this is a criterion:** Need-to-know decisions use consent constraints.
- **Evidence threshold:** An explicit current-state owner and read responsibility; updates/synchronization assessed separately.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `STATE-REQUEST` — Decide whether persistent request/session state is required

- **Components:** C6
- **Source interaction:** Single-request R7 pilot; no multi-request session flow selected (B §A R7; B Table C R7; analyst-set scope)
- **Why this is a criterion:** Statefulness should be justified by required behaviour, not assumed for every gateway.
- **Evidence threshold:** Mark N/A only for this fixed single-request case; cannot infer the entire C6 service is stateless.
- **Baseline verdict:** n/a
- **Combined refinement verdict:** n/a

#### `STATE-CONSENT-COORDINATION` — Decide whether mid-request consent updates must be coordinated

- **Components:** C4 ↔ C14
- **Source interaction:** Fixed consent snapshot in pilot (A §A.0 consent role; analyst-set scope)
- **Why this is a criterion:** Dynamic consent updates would require additional state/interface rules.
- **Evidence threshold:** Mark N/A only because consent updates are excluded; does not validate update propagation.
- **Baseline verdict:** n/a
- **Combined refinement verdict:** n/a

#### `C4-OBLIGATIONS-PREPARATION` — Determine and prepare the applicable disclosure restrictions

- **Components:** C4
- **Source interaction:** C4 -> C6: decision + obligations (B Table C R7; B Section A R7); Appendix A Table A-0, C4
- **Why this is a criterion:** Returning obligations presupposes determining which obligations apply. Table C attributes both to C4, so preparation is a distinct architectural responsibility from the return of the decision.
- **Evidence threshold:** Documented allocation of policy/consent evaluation and applicable obligation preparation to C4 as a parent component or equivalent existing elements is sufficient at the selected reference-architecture level. A named C4.4 is not required. The baseline preparation judgment is an explicit documentary inference; algorithm correctness and interface adequacy remain separate.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `C6-OBLIGATIONS-COLLECTIVE-ALLOCATION` — Allocate selected disclosure restrictions to participating roles

- **Components:** C6;C15
- **Source interaction:** Enforce: C6 (mask/filter) + C15 (labels/filters) (B Table C R7); Appendix A Table A-0, C6 and C15
- **Why this is a criterion:** Each applicable restriction needs a responsible architectural role. Interaction adequacy and final release are assessed separately.
- **Evidence threshold:** The documents allocate each selected masking/date/filter restriction to C6, C15 or an equivalent combination. Parent-component responsibilities can suffice; a named C6.6 is not required for this allocation check. Assess interaction adequacy, final release and specific mechanism availability separately.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

### Supplementary audit criteria

#### `C5-AUDIT` — Record allowed and denied access

- **Components:** C5
- **Source interaction:** C6 → C5: permitted/denied action logged (B §A R7; B Table C R7)
- **Why this is a criterion:** The R7 flow explicitly names basic audit even though current direct-coverage boundary separates it.
- **Evidence threshold:** Documented audit role for permit/deny events; richer enforcement detail assessed separately.
- **Baseline verdict:** supported
- **Combined refinement verdict:** supported

#### `I5-AUDIT` — Transmit audit event information

- **Components:** C6 ↔ C5
- **Source interaction:** C6 → C5: audit handoff (B §A R7; B Table C R7)
- **Why this is a criterion:** Audit needs shared event contents between producer and receiver.
- **Evidence threshold:** Evidence of required event fields and C6/C5 responsibilities for decisions and enforcement outcomes.
- **Baseline verdict:** **unresolved**
- **Combined refinement verdict:** **unresolved**

#### `C5-ENFORCEMENT-OUTCOME` — Record applied or blocked restrictions

- **Components:** C5
- **Source interaction:** C6 enforcement → C5 audit (B §A R7; B Table C R7; strengthened assessor criterion)
- **Why this is a criterion:** An audit trail may need more than decision allow/deny.
- **Evidence threshold:** Explicit requirement/design evidence for applied-vs-blocked restriction records; not inferred from basic logging.
- **Baseline verdict:** **unresolved**
- **Combined refinement verdict:** **unresolved**

### Separate diagnostic criteria

#### `C6-OBLIGATIONS-MECHANISM` — Specific C6.6 gateway enforcement allocation (diagnostic)

- **Components:** C6
- **Source interaction:** Appendix A Table A-0, C6 deployment column
- **Why this is a criterion:** The assessed inventory/deployment records a specific gateway-allocation omission. This diagnostic is separate from whether C6+C15 or an equivalent arrangement collectively provides the required behavior.
- **Evidence threshold:** An explicit allocation of the specified C6.6 minimization mechanism to the participating gateway instances. A documented omission supports the diagnostic finding only; it does not establish absence of equivalent collective enforcement.
- **Baseline verdict:** **unsupported**
- **Combined refinement verdict:** supported


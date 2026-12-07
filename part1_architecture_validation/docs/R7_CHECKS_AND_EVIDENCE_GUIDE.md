# R7 checks, code and evidence — current documentary guide

**For Part 1.1 and Part 1.2 review.** Paths below are relative to `part1_architecture_validation/`.

Start with the root README. This guide is a snapshot generated from the current R7 models and regenerated CSVs. It presents recorded judgments; it does not independently validate source truth or implementation.

## A. Current scope and counts

One authenticated request with fixed policy and consent.

C4.2 holds current consent. C14 and consent changes are out of scope.

The current model has **15 unique direct criteria**, including **13 applicable baseline criteria**, plus **3 supplementary audit checks** and **1 separate diagnostic check**. Not-applicable criteria do not count as supported evidence.

| Configuration | Coverage | Supported | Unsupported | Unresolved | Not applicable |
| --- | --- | --- | --- | --- | --- |
| baseline | undetermined | 9 | 0 | 4 | 2 |
| C4_star_only | undetermined | 9 | 0 | 4 | 2 |
| C6_star_only | undetermined | 10 | 0 | 3 | 2 |
| C4_C6_star | undetermined | 10 | 0 | 3 | 2 |

Counts are not percentages or independent evidence of a better architecture. They depend on the declared criterion set and recorded reviews. A changed denominator must be explained before comparing versions.

## B. Exact direct criteria and baseline judgments

Definition: `models/r7_reference_assessment.json`, `checks` and the unique union of `capabilities[].mandatory_checks`. Selected review: `results/reference_criterion_assessment.csv` filtered to `configuration=baseline` and `scope=direct`.

| Check | Kind | Components | Criterion | Baseline verdict | Review rationale | Review evidence |
| --- | --- | --- | --- | --- | --- | --- |
| C4-DECISION | behaviour | C4 | C4 decides whether access is allowed or deny. | supported | Appendix B assigns policy and consent decisions to C4. This documents the role, not the running code. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |
| C4-OBLIGATIONS | behaviour | C4 | C4 returns the decision and required restrictions. | supported | Appendix B says C4 returns obligations with its decision. It does not prove every rule is selected correctly. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| C4-OBLIGATIONS-PREPARATION | behaviour | C4 | Does the documented architecture allocate responsibility for determining and preparing the applicable R7 disclosure obligations through its existing C4 elements or an equivalent architectural arrangement? | supported | The R7 baseline flow assigns C4 policy/consent evaluation and returning applicable disclosure obligations. Under the declared parent-component allocation threshold, this supports obligation-preparation responsibility at the C4 component level as a documentary inference. It does not establish selection-algorithm correctness, interface adequacy or runtime implementation. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |
| C6-DECISION | behaviour | C6 | C6 follows the allow or deny decision from C4. | supported | Appendix B describes permitted access and denial through C6. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |
| C6-OBLIGATIONS-ASSIGNED | behaviour | C6 | Responsibility for applying masking and filtering before release is assigned to C6. | supported | Appendix B assigns masking and filtering to C6. Full execution is assessed separately. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | behaviour | C6\|C15 | Does the documented architecture allocate responsibility for applying every applicable R7 masking/filtering obligation before data release through the participating C6 and C15 elements or an equivalent architectural arrangement? | undetermined | Table C describes C6 masking/filtering and C15 labels/filters, and Table A-0 lists C15.4 Authorization Filter. Table A-0 explicitly reports missing C6.6 allocation, but the supplied evidence does not establish whether the remaining C6+C15.4 arrangement provides equivalent allocation for all applicable R7 restrictions. The C6.6-specific omission remains a separate diagnostic observation. | Requirements Appendix B, Table C R7 \| Appendix_A_corrected(1).docx, Table A-0, C6 and C15 \| r7_baseline_sufficiency_review.md, Section 3 |
| C15-SCOPE | behaviour | C15 | The architecture assigns C15 responsibility for retrieving and filtering records according to the authorized scope. | supported | Appendix B assigns scoped FHIR retrieval and filters to C15. Coordination with C6 still needs review. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| I1-REQUEST | interface | C4\|C6 | C6 sends request details to C4. | supported | Appendix B specifies subject, resource, action, purpose and relevant consent in the policy flow. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |
| I2-RESPONSE | interface | C4\|C6 | Does the architecture sufficiently specify the decision and obligation information exchanged between C4 and C6? | undetermined | The flow mentions obligations but does not define their shared meaning or failure handling. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| I3-SCOPE | interface | C6\|C15 | Does the architecture specify how authorized record scope is communicated and preserved between C6 and C15? | undetermined | The flow assigns both roles but does not explain their shared scope rules. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| I4-DATA | interface | C6\|C15 | Does the architecture specify how restrictions are preserved through retrieval and final data release? | undetermined | Appendix B specifies that C6 returns a filtered FHIR bundle to the client, and assigns masking/filtering responsibilities to C6 and C15. However, the reviewed R7 flow does not sufficiently specify the final-release condition, including how unapplied mandatory restrictions prevent disclosure. Therefore, preservation of all required restrictions through final disclosure remains undetermined. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| STATE-POLICY | state | C4 | An owner of policy definitions is identified. | supported | Appendix A lists C4.2 as the Policy Registry; actual storage is not verified. | Appendix_A_corrected(1).docx, Table A-0 |
| STATE-CONSENT | state | C4 | An owner of current consent is identified. | supported | Appendix A Section A.0 assigns current consent to C4.2, separately from C14 credentials. | Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |
| STATE-REQUEST | state | C6 | A persistent session owner is necessary for this R7 case. | not_applicable | Not needed in this one-request pilot. This does not prove the whole gateway is stateless. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |
| STATE-CONSENT-COORDINATION | state | C4\|C14 | Consent updates are coordinated during this request. | not_applicable | Not assessed: the selected request uses fixed consent; updates are outside scope. | r7_reference_assessment.json, assessment_scope: analyst-selected fixed-snapshot boundary \| Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |

Supported responsibilities document roles at the assessed architectural depth; they do not certify running code. An unresolved interaction does not automatically mean that the components fail. Preserve the actual assessor origin and independent-review status.

## C. How Part 1.1 is performed

1. Derive the selected R7 capabilities and required observable behavior from the requirement evidence.
2. Identify candidate component responsibilities, essential interactions and relevant state in the flow/mapping models. Candidate labels are not coverage verdicts.
3. Review source evidence against an explicit architectural sufficiency threshold. Record the verdict, rationale, assessor provenance and evidence in the assessment JSON.
4. For each configuration, `review()` selects its whole configuration override when one exists; otherwise it selects the shared assessment. Fields are not merged from a partial override.
5. `run()` writes criterion rows and aggregates component, capability and requirement coverage. The CSVs are outputs of those reviews, not a second source of independent judgments.

| Output | Interpretation |
| --- | --- |
| `reference_criterion_assessment.csv` | One selected review per check/configuration, including direct, supplementary and diagnostic scopes. |
| `reference_component_coverage.csv` | A component's assigned contribution from direct checks; not whether that component alone fulfills all R7. |
| `reference_capability_coverage.csv` | Aggregation of the mandatory checks for each capability. |
| `reference_requirement_coverage.csv` | Aggregation of the unique union of mandatory checks, counting shared checks once. |

Component counts overlap and must not be added to obtain the requirement total. Source documents, raw component files and candidate mappings still require review; the coverage script does not inspect their documentary truth.

## D. How Part 1.2 is performed

The active comparison uses baseline, C4* only, C6* only and both refinements under the same criteria. Configuration definitions are in `models/refined_variations.json`; configuration-specific documentary judgments are in the assessment JSON.

| Direct check | baseline | C4_star_only | C6_star_only | C4_C6_star |
| --- | --- | --- | --- | --- |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | undetermined | undetermined | supported | supported |

C4 obligation preparation is supported in all four configurations under the parent-component allocation threshold, as a documentary inference. C4.4 makes internal allocation explicit without increasing the recorded preparation support. Independent review remains pending. The only remaining direct allocation difference in this revision concerns C6+C15 enforcement; I2-I4 remain unresolved.

For each changed judgment, inspect its evidence and rationale in the criterion CSV. A named allocation can clarify responsibility while information semantics, collective sufficiency and final release remain unresolved. Apply the same sufficiency threshold to baseline and refined descriptions; review equivalent existing arrangements before asserting necessity.

The recorded ATAM interpretation is in `results/atam_comparison.csv`. It is not automatically reproduced independent gap evidence. Documentary overrides are not an executable component experiment or a completed performance analysis.

## E. Supporting audit and specific diagnostics

Audit has a separate output, `reference_supporting_flow_coverage.csv`. It is excluded from direct pilot counts; that does not make auditing irrelevant to the full source requirement.

| Audit check | Baseline verdict | Rationale |
| --- | --- | --- |
| C5-AUDIT | supported | Appendix B assigns access logging to C5; detailed enforcement logs are not proven. |
| I5-AUDIT | undetermined | The audit interaction is named, but the required event contents are unclear. |
| C5-ENFORCEMENT-OUTCOME | undetermined | The documents do not clearly establish this extra audit detail. |

Specific diagnostics appear in `reference_diagnostic_findings.csv` and do not determine direct capability coverage by themselves.

| Diagnostic check | Baseline verdict | Rationale |
| --- | --- | --- |
| C6-OBLIGATIONS-MECHANISM | unsupported | Appendix A, Table A-0, identifies C6.6 Data Minimizer as a Privacy &amp; Policy responsibility but reports that it is not enforced at any gateway instance in the assessed baseline. The enforcement responsibility exists, but the required gateway-instance allocation is absent. |

## F. Active code and structural checks

| File | Current role |
| --- | --- |
| `assess_reference_coverage.py` | Reads the two R7 assessment/variation models, selects recorded judgments and writes the direct, audit, diagnostic and report outputs. |
| `check_model_consistency.py`, `check_traceability.py` | Additional structural checks. Confirm their requirement filters and expected mapping format before using combined R7/R2 models. They do not prove evidence truth or runtime correctness. |
| `assess_variations.py` | A documentary variation companion; it is not needed as a runtime input to the active coverage command and does not execute deployed variants. |
| `r7_baseline_sufficiency_review.md`, `evidence/` | Review reasoning, derivation and remaining source questions. Keep them consistent with the active criterion set. |

From the repository root:

```bash
python part1_architecture_validation/assess_reference_coverage.py
```

## G. Trace one current claim: I2

1. Requirement evidence identifies a C4 decision/obligation response consumed by C6.
2. The flow/mapping identifies the responsibility and information dependency.
3. The assessment JSON defines `I2-RESPONSE` and records each selected review.
| Configuration | Recorded I2 verdict | Rationale |
| --- | --- | --- |
| baseline | undetermined | The flow mentions obligations but does not define their shared meaning or failure handling. |
| C4_star_only | undetermined | The flow mentions obligations but does not define their shared meaning or failure handling. |
| C6_star_only | undetermined | The flow mentions obligations but does not define their shared meaning or failure handling. |
| C4_C6_star | undetermined | The flow mentions obligations but does not define their shared meaning or failure handling. |

The verdict is derived from the documented review. No new logical contract or archived synthetic test pass is imported as baseline evidence.

## H. Archive and Part 2 boundary

Earlier logical-design examples and assumption-based availability experiments are historical material under `Archives/`. Their old criterion totals, synthetic test passes and full-within-model outcomes are not current documentary results. They are not prerequisites of the active run.

Part 2 still requires a bounded executable scenario, explicit assumptions, functional verification, workload and resource parameters, and complete-flow measurements. Documentary uncertainty does not prohibit a conditional performance study. A baseline/refined performance claim needs an evidenced execution or resource difference rather than different component names.

The previous local guide, including its historical experiment descriptions, is preserved at [../Archives/r7_workflow_before_cleanup_20261206_202344_700226/docs/R7_CHECKS_AND_EVIDENCE_GUIDE.md](../Archives/r7_workflow_before_cleanup_20261206_202344_700226/docs/R7_CHECKS_AND_EVIDENCE_GUIDE.md).

This guide is a generated snapshot. Regenerate or update it when criteria, scope or recorded judgments change.

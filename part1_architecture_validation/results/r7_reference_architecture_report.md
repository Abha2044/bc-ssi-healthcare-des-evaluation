# R7 reference-architecture assessment

This report assesses the conceptual reference architecture using explicit criterion reviews. It does not infer a verdict from a citation or execute the component variants.

## Coverage rules

Full: all applicable mandatory checks are supported. Partial: supported and unsupported checks coexist with no unresolved checks. None: all applicable checks are unsupported. Any unresolved mandatory check, or no applicable checks, leaves coverage undetermined. Direct R7 coverage uses capability checks only. Supplementary audit is reported separately. Proposed-design results must not be interpreted as historical baseline evidence.

## Baseline-versus-refined component comparison

Descriptions come from refined_variations.json; interface criteria and uncertainty come from the recorded reviews. Appendix A operational findings retain their ATAM-derived origin. This table does not infer missing behaviour from a missing subcomponent name.

| Aspect | C4 baseline | C4* refined | C6 baseline | C6* refined |
| --- | --- | --- | --- | --- |
| Behaviour | C4 evaluates policy/consent and returns the access decision with applicable disclosure restrictions. | Prepare restrictions to send with the C4 access decision. | C6 checks access and applies restrictions before releasing records. | Make data-minimization enforcement available at each C6 gateway. |
| Architectural difference | Appendix A lists C4.1-C4.3 and reports no named C4.4 Obligation Handler. This specific inventory statement does not by itself establish absent parent-component preparation responsibility. Reported origin: ATAM-derived, not independently verified | add_subcomponent / C4.4 / Obligation Handler. Makes internal obligation-preparation allocation explicit. The baseline already has a documented parent-component obligation-producing role; unique necessity is not established by adding the name. | Appendix A reports C6.6 specified as a Privacy &amp; Policy responsibility but not enforced at any gateway instance in the assessed baseline. This is a reported mechanism-allocation finding, not independent deployment verification. Reported origin: ATAM-derived, not independently verified | operationalise_specified_capability / C6.6 / Data Minimizer. Operationalizes the specified C6.6 gateway allocation reported missing by ATAM. Baseline C6/C15 conceptual responsibilities are assessed separately from the availability of this named mechanism. Equivalent runtime enforcement is not established here. |
| Interfaces | Required interaction criteria (compatibility assessed separately): C6 sends request details to C4. / Does the architecture describe an understandable decision-and-restriction response from C4 to C6 at the conceptual level? | Requires the C4-to-C6 decision/obligation exchange. Its conceptual adequacy is assessed separately; this variation record does not establish a production API or implementation interoperability. | Required interaction criteria (compatibility assessed separately): C6 sends request details to C4. / Does the architecture describe an understandable decision-and-restriction response from C4 to C6 at the conceptual level? / Does the architecture describe authorized scope governing retrieval across C6 and C15 at the conceptual level? / Does the architecture establish restricted final disclosure, including the outcome when a mandatory restriction cannot complete? / C6 sends C5 the information needed for audit. | Requires cooperation with C4 decision/obligation information and C15 scoped retrieval. Conceptual adequacy is assessed separately; exact production contracts are not established by this variation record. |
| State | Policy definitions: C4.2 is the named policy registry. Actual storage and consistency are not tested. / Current consent state: C4.2 holds current consent. Consent synchronization is not tested. | No new persistent state owner is established. | Decision and obligations for the current request: No persistent owner is claimed. A temporary request does not require a stored session. | This request does not imply persistent session state. |
| Remaining uncertainty | No unresolved assigned checks in this recorded review; implementation is not assessed. | No unresolved assigned checks in this recorded review; implementation is not assessed. | I4-DATA: What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? / I5-AUDIT: What audit event does C6 send to C5? | I4-DATA: What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? / I5-AUDIT: What audit event does C6 send to C5? |
| Configuration coverage | baseline: undetermined (12 supported, 1 unresolved). Whole configuration, not component-alone coverage. | C4_star_only: undetermined (12 supported, 1 unresolved). Whole configuration, not component-alone coverage. | baseline: undetermined (12 supported, 1 unresolved). Whole configuration, not component-alone coverage. | C6_star_only: undetermined (12 supported, 1 unresolved). Whole configuration, not component-alone coverage. |
| Source basis | RequirementsAppendixB-refined(2).docx, Section A R7 and Tables A/C R7 / Appendix_A_corrected(1).docx, Table A-0 / Appendix_A_corrected(1).docx, Section A.0 consent-role clarification | Appendix_A_corrected(1).docx, Table A-11 / Appendix_A_corrected(1).docx, Table A-11.2 / Appendix_A_corrected(1).docx, Table A-13 | RequirementsAppendixB-refined(2).docx, Section A R7 and Tables A/C R7 / Appendix_A_corrected(1).docx, Table A-0 | Appendix_A_corrected(1).docx, Table A-11 / Appendix_A_corrected(1).docx, Table A-11.2 / Appendix_A_corrected(1).docx, Table A-12 |

C4* and C6* columns describe each individual replacement. The combined configuration is assessed in the results below. The separately labelled proposed logical design contains additional rules and must not be treated as evidence of a refinement-only improvement.

## Configuration results

| Configuration | Evidence type | Coverage | Supported | Unsupported | Unresolved | Not applicable |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | documented_baseline_design | undetermined | 12 | 0 | 1 | 2 |
| C4_star_only | atam_derived_refinement | undetermined | 12 | 0 | 1 | 2 |
| C6_star_only | atam_derived_refinement | undetermined | 12 | 0 | 1 | 2 |
| C4_C6_star | atam_derived_refinement | undetermined | 12 | 0 | 1 | 2 |

Reviews are inherited from the shared assessment unless an explicit configuration override is supplied. Identical results therefore do not establish that baseline and refined implementations behave identically.

## Capability coverage

| Configuration | Capability | Coverage | Unresolved checks |
| --- | --- | --- | --- |
| baseline | enforce_need_to_know_decision | undetermined | I4-DATA |
| baseline | enforce_disclosure_obligations | undetermined | I4-DATA |
| C4_star_only | enforce_need_to_know_decision | undetermined | I4-DATA |
| C4_star_only | enforce_disclosure_obligations | undetermined | I4-DATA |
| C6_star_only | enforce_need_to_know_decision | undetermined | I4-DATA |
| C6_star_only | enforce_disclosure_obligations | undetermined | I4-DATA |
| C4_C6_star | enforce_need_to_know_decision | undetermined | I4-DATA |
| C4_C6_star | enforce_disclosure_obligations | undetermined | I4-DATA |

## Individual component contributions

Each result concerns that component’s assigned checks, not its ability to satisfy all of R7 alone.

| Configuration | Component | Contribution coverage | Unresolved checks |
| --- | --- | --- | --- |
| baseline | C14 | not_applicable | 0 |
| baseline | C15 | undetermined | 1 |
| baseline | C4 | full | 0 |
| baseline | C6 | undetermined | 1 |
| C4_star_only | C14 | not_applicable | 0 |
| C4_star_only | C15 | undetermined | 1 |
| C4_star_only | C4 | full | 0 |
| C4_star_only | C6 | undetermined | 1 |
| C6_star_only | C14 | not_applicable | 0 |
| C6_star_only | C15 | undetermined | 1 |
| C6_star_only | C4 | full | 0 |
| C6_star_only | C6 | undetermined | 1 |
| C4_C6_star | C14 | not_applicable | 0 |
| C4_C6_star | C15 | undetermined | 1 |
| C4_C6_star | C4 | full | 0 |
| C4_C6_star | C6 | undetermined | 1 |

## Three-level R7 assessment — baseline

This is a presentation of existing documented judgments, not a new scoring method or independent validation.

### Level 1 — Required capabilities

Capability coverage is derived from applicable required checks, not independently scored at this level.

| Capability | Recorded coverage |
| --- | --- |
| enforce_need_to_know_decision | undetermined |
| enforce_disclosure_obligations | undetermined |

### Level 2 — Architectural responsibilities and allocation

| Check | Recorded verdict |
| --- | --- |
| C4-DECISION | supported |
| C4-OBLIGATIONS | supported |
| C4-OBLIGATIONS-PREPARATION | supported |
| C6-DECISION | supported |
| C6-OBLIGATIONS-ASSIGNED | supported |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | supported |
| C15-SCOPE | supported |

### Level 3 — Necessary interactions

| Check | Recorded verdict |
| --- | --- |
| I1-REQUEST | supported |
| I2-RESPONSE | supported |
| I3-SCOPE | supported |
| I4-DATA | undetermined |

### Supporting state (cross-cutting)

| Check | Recorded verdict |
| --- | --- |
| STATE-POLICY | supported |
| STATE-CONSENT | supported |
| STATE-REQUEST | not_applicable |
| STATE-CONSENT-COORDINATION | not_applicable |

The C6.6-specific allocation finding remains a separate diagnostic and does not determine direct capability coverage by itself.

## Supporting audit completeness

These checks do not determine direct R7 coverage.

| Configuration | Evidence type | Coverage | Unresolved checks |
| --- | --- | --- | --- |
| baseline | documented_baseline_design | undetermined | C5-ENFORCEMENT-OUTCOME\|I5-AUDIT |
| C4_star_only | atam_derived_refinement | undetermined | C5-ENFORCEMENT-OUTCOME\|I5-AUDIT |
| C6_star_only | atam_derived_refinement | undetermined | C5-ENFORCEMENT-OUTCOME\|I5-AUDIT |
| C4_C6_star | atam_derived_refinement | undetermined | C5-ENFORCEMENT-OUTCOME\|I5-AUDIT |

## Diagnostic architectural findings (not counted in R7 coverage)

These observations concern specific allocations, not the sufficiency of the entire capability.

| Configuration | Diagnostic check | Verdict | Rationale |
| --- | --- | --- | --- |
| baseline | C6-OBLIGATIONS-MECHANISM | unsupported | Appendix A, Table A-0, specifies C6.6 Data Minimizer as a Privacy &amp; Policy responsibility but reports that it is not enforced at any gateway instance in the assessed baseline. This supports an unsupported verdict for the specific C6.6 allocation diagnostic. Whether existing C6/C15 roles provide equivalent enforcement is assessed separately. This finding retains its ATAM-derived documentary origin. |
| C4_star_only | C6-OBLIGATIONS-MECHANISM | unsupported | Appendix A, Table A-0, specifies C6.6 Data Minimizer as a Privacy &amp; Policy responsibility but reports that it is not enforced at any gateway instance in the assessed baseline. This supports an unsupported verdict for the specific C6.6 allocation diagnostic. Whether existing C6/C15 roles provide equivalent enforcement is assessed separately. This finding retains its ATAM-derived documentary origin. |
| C6_star_only | C6-OBLIGATIONS-MECHANISM | supported | Appendix A, Tables A-11.2 and A-12, explicitly specify C6.6 Data Minimizer at the gateway instances across the refined architecture. This supports architectural allocation, not verified runtime enforcement. |
| C4_C6_star | C6-OBLIGATIONS-MECHANISM | supported | Appendix A, Tables A-11.2 and A-12, explicitly specify C6.6 Data Minimizer at the gateway instances across the refined architecture. This supports architectural allocation, not verified runtime enforcement. |

## Separate ATAM comparison

This supplied interpretation is not independently reproduced gap evidence.

| ATAM gap | Interpretation |
| --- | --- |
| G2 | Baseline C4 preparation and obligation-return responsibilities are supported at the conceptual parent-component level. C4.4 makes internal allocation explicit. Missing baseline preparation behavior and the unique necessity of C4.4 are not established. |
| G3 | Appendix A explicitly reports C6.6 not enforced at any baseline gateway instance. That specific unsupported diagnostic is preserved; C6* explicitly supplies the target allocation. Conceptual C6/C15 responsibility allocation is supported in both configurations. Equivalent baseline runtime enforcement and unique refinement necessity are not established. |
|  | I2 decision-response meaning and I3 scoped retrieval are supported at the conceptual level. I4 remains undetermined specifically for the included mandatory-enforcement failure outcome. These are documentary reassessments, not architectural changes or independent rediscovery of ATAM gaps. |

## Archived experimental work

Proposed-model experiments are archived and are not required for regenerating this report. Documentary coverage is unaffected.

## Reviewed criteria and evidence

### baseline

| Check | Kind | Verdict | Review origin | Rationale | Review evidence | Open questions |
| --- | --- | --- | --- | --- | --- | --- |
| C4-DECISION | behaviour | supported | shared_assessment | Appendix B assigns policy and consent decisions to C4. This documents the role, not the running code. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C4-OBLIGATIONS | behaviour | supported | shared_assessment | Appendix B says C4 returns obligations with its decision. It does not prove every rule is selected correctly. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C4-OBLIGATIONS-PREPARATION | behaviour | supported | shared_assessment | The R7 baseline flow assigns C4 policy/consent evaluation and returning applicable disclosure obligations. Under the declared parent-component allocation threshold, this supports obligation-preparation responsibility at the C4 component level as a documentary inference. It does not establish selection-algorithm correctness, interface adequacy or runtime implementation. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| C6-DECISION | behaviour | supported | shared_assessment | Appendix B describes permitted access and denial through C6. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C6-OBLIGATIONS-ASSIGNED | behaviour | supported | shared_assessment | Appendix B assigns masking and filtering to C6. Full execution is assessed separately. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C6-OBLIGATIONS-MECHANISM | behaviour | unsupported | shared_assessment | Appendix A, Table A-0, specifies C6.6 Data Minimizer as a Privacy &amp; Policy responsibility but reports that it is not enforced at any gateway instance in the assessed baseline. This supports an unsupported verdict for the specific C6.6 allocation diagnostic. Whether existing C6/C15 roles provide equivalent enforcement is assessed separately. This finding retains its ATAM-derived documentary origin. | Appendix_A_corrected.docx, Table A-0, C6 deployment column |  |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | behaviour | supported | shared_assessment | Tables A/C assign masking/filtering to C6 and supporting labels/filters to C15. The R7 narrative identifies field masking, date restrictions and scoped retrieval. Under the parent-component allocation threshold, the selected restrictions therefore have documented architectural providers. Table A-0 separately reports C6.6 not enforced at any gateway instance. That specific diagnostic remains unsupported. This judgment does not establish operational availability or equivalent runtime enforcement. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 \| Appendix_A_corrected(1).docx, Table A-0 C6 and C15 |  |
| C15-SCOPE | behaviour | supported | shared_assessment | Appendix B assigns scoped FHIR retrieval and filters to C15. Coordination with C6 still needs review. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-AUDIT | behaviour | supported | shared_assessment | Appendix B assigns access logging to C5; detailed enforcement logs are not proven. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| I1-REQUEST | interface | supported | shared_assessment | Appendix B specifies subject, resource, action, purpose and relevant consent in the policy flow. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| I2-RESPONSE | interface | supported | shared_assessment | The R7 narrative and Tables A/C describe C4 returning permit/deny with applicable obligations, including field masking and date limits, and C6 applying them. Under the conceptual threshold, this supports the intended decision-and-restriction exchange. Consistent intended interpretation is a documentary inference; implementation interoperability is not verified. Failed enforcement is assessed separately under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I3-SCOPE | interface | supported | shared_assessment | The R7 narrative identifies consent scope, including permissible data types, purposes and valid time ranges. It describes the PEP issuing a scoped FHIR query and returning a filtered FHIR bundle. Tables A/C assign gateway enforcement and FHIR-side filtering. Together these support authorized scope governing the C6-C15 retrieval path at the conceptual level. Scope preservation is a documentary inference from this described path; actual query execution and implementation interoperability are not verified. Final-release failure handling remains under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I4-DATA | interface | undetermined | shared_assessment | The R7 narrative describes returning a filtered FHIR bundle, supporting the intended restricted success response. The retained I4 threshold also assesses the outcome when a mandatory restriction cannot complete. The reviewed passages do not establish that failure outcome. Therefore I4 remains undetermined specifically for that condition. This does not mean the normal filtered response is undocumented or that baseline enforcement has been demonstrated to fail. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 | What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? |
| I5-AUDIT | interface | undetermined | shared_assessment | The audit interaction is named, but the required event contents are unclear. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | What audit event does C6 send to C5? |
| STATE-POLICY | state | supported | shared_assessment | Appendix A lists C4.2 as the Policy Registry; actual storage is not verified. | Appendix_A_corrected(1).docx, Table A-0 |  |
| STATE-CONSENT | state | supported | shared_assessment | Appendix A Section A.0 assigns current consent to C4.2, separately from C14 credentials. | Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |
| STATE-REQUEST | state | not_applicable | shared_assessment | Not needed in this one-request pilot. This does not prove the whole gateway is stateless. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-ENFORCEMENT-OUTCOME | behaviour | undetermined | shared_assessment | The documents do not clearly establish this extra audit detail. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | Does C5 record applied and blocked restrictions? |
| STATE-CONSENT-COORDINATION | state | not_applicable | shared_assessment | Not assessed: the selected request uses fixed consent; updates are outside scope. | r7_reference_assessment.json, assessment_scope: analyst-selected fixed-snapshot boundary \| Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |

### C4_star_only

| Check | Kind | Verdict | Review origin | Rationale | Review evidence | Open questions |
| --- | --- | --- | --- | --- | --- | --- |
| C4-DECISION | behaviour | supported | shared_assessment | Appendix B assigns policy and consent decisions to C4. This documents the role, not the running code. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C4-OBLIGATIONS | behaviour | supported | configuration_override | C4* adds the named C4.4 Obligation handler. That clarifies who prepares restrictions, not whether C6 understands them. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-13 |  |
| C4-OBLIGATIONS-PREPARATION | behaviour | supported | configuration_override | The C4* refinement explicitly allocates responsibility for preparing restrictions to C4.4. This addresses allocation, not shared semantics or runtime correctness. | refined_variations.json, C4_star.change \| Appendix_A_corrected(1).docx, Table A-11.2 |  |
| C6-DECISION | behaviour | supported | shared_assessment | Appendix B describes permitted access and denial through C6. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C6-OBLIGATIONS-ASSIGNED | behaviour | supported | shared_assessment | Appendix B assigns masking and filtering to C6. Full execution is assessed separately. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C6-OBLIGATIONS-MECHANISM | behaviour | unsupported | shared_assessment | Appendix A, Table A-0, specifies C6.6 Data Minimizer as a Privacy &amp; Policy responsibility but reports that it is not enforced at any gateway instance in the assessed baseline. This supports an unsupported verdict for the specific C6.6 allocation diagnostic. Whether existing C6/C15 roles provide equivalent enforcement is assessed separately. This finding retains its ATAM-derived documentary origin. | Appendix_A_corrected.docx, Table A-0, C6 deployment column |  |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | behaviour | supported | shared_assessment | Tables A/C assign masking/filtering to C6 and supporting labels/filters to C15. The R7 narrative identifies field masking, date restrictions and scoped retrieval. Under the parent-component allocation threshold, the selected restrictions therefore have documented architectural providers. Table A-0 separately reports C6.6 not enforced at any gateway instance. That specific diagnostic remains unsupported. This judgment does not establish operational availability or equivalent runtime enforcement. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 \| Appendix_A_corrected(1).docx, Table A-0 C6 and C15 |  |
| C15-SCOPE | behaviour | supported | shared_assessment | Appendix B assigns scoped FHIR retrieval and filters to C15. Coordination with C6 still needs review. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-AUDIT | behaviour | supported | shared_assessment | Appendix B assigns access logging to C5; detailed enforcement logs are not proven. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| I1-REQUEST | interface | supported | shared_assessment | Appendix B specifies subject, resource, action, purpose and relevant consent in the policy flow. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| I2-RESPONSE | interface | supported | shared_assessment | The R7 narrative and Tables A/C describe C4 returning permit/deny with applicable obligations, including field masking and date limits, and C6 applying them. Under the conceptual threshold, this supports the intended decision-and-restriction exchange. Consistent intended interpretation is a documentary inference; implementation interoperability is not verified. Failed enforcement is assessed separately under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I3-SCOPE | interface | supported | shared_assessment | The R7 narrative identifies consent scope, including permissible data types, purposes and valid time ranges. It describes the PEP issuing a scoped FHIR query and returning a filtered FHIR bundle. Tables A/C assign gateway enforcement and FHIR-side filtering. Together these support authorized scope governing the C6-C15 retrieval path at the conceptual level. Scope preservation is a documentary inference from this described path; actual query execution and implementation interoperability are not verified. Final-release failure handling remains under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I4-DATA | interface | undetermined | shared_assessment | The R7 narrative describes returning a filtered FHIR bundle, supporting the intended restricted success response. The retained I4 threshold also assesses the outcome when a mandatory restriction cannot complete. The reviewed passages do not establish that failure outcome. Therefore I4 remains undetermined specifically for that condition. This does not mean the normal filtered response is undocumented or that baseline enforcement has been demonstrated to fail. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 | What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? |
| I5-AUDIT | interface | undetermined | shared_assessment | The audit interaction is named, but the required event contents are unclear. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | What audit event does C6 send to C5? |
| STATE-POLICY | state | supported | shared_assessment | Appendix A lists C4.2 as the Policy Registry; actual storage is not verified. | Appendix_A_corrected(1).docx, Table A-0 |  |
| STATE-CONSENT | state | supported | shared_assessment | Appendix A Section A.0 assigns current consent to C4.2, separately from C14 credentials. | Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |
| STATE-REQUEST | state | not_applicable | shared_assessment | Not needed in this one-request pilot. This does not prove the whole gateway is stateless. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-ENFORCEMENT-OUTCOME | behaviour | undetermined | shared_assessment | The documents do not clearly establish this extra audit detail. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | Does C5 record applied and blocked restrictions? |
| STATE-CONSENT-COORDINATION | state | not_applicable | shared_assessment | Not assessed: the selected request uses fixed consent; updates are outside scope. | r7_reference_assessment.json, assessment_scope: analyst-selected fixed-snapshot boundary \| Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |

### C6_star_only

| Check | Kind | Verdict | Review origin | Rationale | Review evidence | Open questions |
| --- | --- | --- | --- | --- | --- | --- |
| C4-DECISION | behaviour | supported | shared_assessment | Appendix B assigns policy and consent decisions to C4. This documents the role, not the running code. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C4-OBLIGATIONS | behaviour | supported | shared_assessment | Appendix B says C4 returns obligations with its decision. It does not prove every rule is selected correctly. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C4-OBLIGATIONS-PREPARATION | behaviour | supported | shared_assessment | The R7 baseline flow assigns C4 policy/consent evaluation and returning applicable disclosure obligations. Under the declared parent-component allocation threshold, this supports obligation-preparation responsibility at the C4 component level as a documentary inference. It does not establish selection-algorithm correctness, interface adequacy or runtime implementation. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| C6-DECISION | behaviour | supported | shared_assessment | Appendix B describes permitted access and denial through C6. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C6-OBLIGATIONS-ASSIGNED | behaviour | supported | configuration_override | C6* makes C6.6 operationally explicit; the baseline already documents filtering. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-13 |  |
| C6-OBLIGATIONS-MECHANISM | behaviour | supported | configuration_override | Appendix A, Tables A-11.2 and A-12, explicitly specify C6.6 Data Minimizer at the gateway instances across the refined architecture. This supports architectural allocation, not verified runtime enforcement. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-12 |  |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | behaviour | supported | configuration_override | C6* explicitly allocates C6.6 alongside C15 filtering. Conceptual responsibility allocation is supported in both baseline and refinement. The specific C6.6 availability difference is recorded by the diagnostic. Interaction adequacy and final release remain separate checks. | refined_variations.json, C6_star.change \| Appendix_A_corrected(1).docx, Table A-11.2 and A-12 |  |
| C15-SCOPE | behaviour | supported | shared_assessment | Appendix B assigns scoped FHIR retrieval and filters to C15. Coordination with C6 still needs review. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-AUDIT | behaviour | supported | shared_assessment | Appendix B assigns access logging to C5; detailed enforcement logs are not proven. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| I1-REQUEST | interface | supported | shared_assessment | Appendix B specifies subject, resource, action, purpose and relevant consent in the policy flow. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| I2-RESPONSE | interface | supported | shared_assessment | The R7 narrative and Tables A/C describe C4 returning permit/deny with applicable obligations, including field masking and date limits, and C6 applying them. Under the conceptual threshold, this supports the intended decision-and-restriction exchange. Consistent intended interpretation is a documentary inference; implementation interoperability is not verified. Failed enforcement is assessed separately under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I3-SCOPE | interface | supported | shared_assessment | The R7 narrative identifies consent scope, including permissible data types, purposes and valid time ranges. It describes the PEP issuing a scoped FHIR query and returning a filtered FHIR bundle. Tables A/C assign gateway enforcement and FHIR-side filtering. Together these support authorized scope governing the C6-C15 retrieval path at the conceptual level. Scope preservation is a documentary inference from this described path; actual query execution and implementation interoperability are not verified. Final-release failure handling remains under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I4-DATA | interface | undetermined | shared_assessment | The R7 narrative describes returning a filtered FHIR bundle, supporting the intended restricted success response. The retained I4 threshold also assesses the outcome when a mandatory restriction cannot complete. The reviewed passages do not establish that failure outcome. Therefore I4 remains undetermined specifically for that condition. This does not mean the normal filtered response is undocumented or that baseline enforcement has been demonstrated to fail. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 | What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? |
| I5-AUDIT | interface | undetermined | shared_assessment | The audit interaction is named, but the required event contents are unclear. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | What audit event does C6 send to C5? |
| STATE-POLICY | state | supported | shared_assessment | Appendix A lists C4.2 as the Policy Registry; actual storage is not verified. | Appendix_A_corrected(1).docx, Table A-0 |  |
| STATE-CONSENT | state | supported | shared_assessment | Appendix A Section A.0 assigns current consent to C4.2, separately from C14 credentials. | Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |
| STATE-REQUEST | state | not_applicable | shared_assessment | Not needed in this one-request pilot. This does not prove the whole gateway is stateless. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-ENFORCEMENT-OUTCOME | behaviour | undetermined | shared_assessment | The documents do not clearly establish this extra audit detail. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | Does C5 record applied and blocked restrictions? |
| STATE-CONSENT-COORDINATION | state | not_applicable | shared_assessment | Not assessed: the selected request uses fixed consent; updates are outside scope. | r7_reference_assessment.json, assessment_scope: analyst-selected fixed-snapshot boundary \| Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |

### C4_C6_star

| Check | Kind | Verdict | Review origin | Rationale | Review evidence | Open questions |
| --- | --- | --- | --- | --- | --- | --- |
| C4-DECISION | behaviour | supported | shared_assessment | Appendix B assigns policy and consent decisions to C4. This documents the role, not the running code. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C4-OBLIGATIONS | behaviour | supported | configuration_override | C4* adds the named C4.4 Obligation handler. Shared meaning with C6 is still open. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-13 |  |
| C4-OBLIGATIONS-PREPARATION | behaviour | supported | configuration_override | C4* explicitly allocates obligation preparation to C4.4; communication and enforcement semantics are evaluated separately. | refined_variations.json, C4_star.change \| Appendix_A_corrected(1).docx, Table A-11.2 |  |
| C6-DECISION | behaviour | supported | shared_assessment | Appendix B describes permitted access and denial through C6. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| C6-OBLIGATIONS-ASSIGNED | behaviour | supported | configuration_override | C6* makes C6.6 operationally explicit; contract meaning is still unproven. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-13 |  |
| C6-OBLIGATIONS-MECHANISM | behaviour | supported | configuration_override | Appendix A, Tables A-11.2 and A-12, explicitly specify C6.6 Data Minimizer at the gateway instances across the refined architecture. This supports architectural allocation, not verified runtime enforcement. | Appendix_A_corrected(1).docx, Table A-11.2 \| Appendix_A_corrected(1).docx, Table A-12 |  |
| C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | behaviour | supported | configuration_override | C6* explicitly allocates C6.6 alongside C15 filtering. Conceptual responsibility allocation is supported in both baseline and refinement. The specific C6.6 availability difference is recorded by the diagnostic. Interaction adequacy and final release remain separate checks. | refined_variations.json, C6_star.change \| Appendix_A_corrected(1).docx, Table A-11.2 and A-12 |  |
| C15-SCOPE | behaviour | supported | shared_assessment | Appendix B assigns scoped FHIR retrieval and filters to C15. Coordination with C6 still needs review. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-AUDIT | behaviour | supported | shared_assessment | Appendix B assigns access logging to C5; detailed enforcement logs are not proven. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| I1-REQUEST | interface | supported | shared_assessment | Appendix B specifies subject, resource, action, purpose and relevant consent in the policy flow. | Requirements Appendix B, Section A R7 \| Requirements Appendix B, Table C R7 |  |
| I2-RESPONSE | interface | supported | shared_assessment | The R7 narrative and Tables A/C describe C4 returning permit/deny with applicable obligations, including field masking and date limits, and C6 applying them. Under the conceptual threshold, this supports the intended decision-and-restriction exchange. Consistent intended interpretation is a documentary inference; implementation interoperability is not verified. Failed enforcement is assessed separately under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I3-SCOPE | interface | supported | shared_assessment | The R7 narrative identifies consent scope, including permissible data types, purposes and valid time ranges. It describes the PEP issuing a scoped FHIR query and returning a filtered FHIR bundle. Tables A/C assign gateway enforcement and FHIR-side filtering. Together these support authorized scope governing the C6-C15 retrieval path at the conceptual level. Scope preservation is a documentary inference from this described path; actual query execution and implementation interoperability are not verified. Final-release failure handling remains under I4. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Table A R7 \| RequirementsAppendixB-refined(2).docx, Table C R7 |  |
| I4-DATA | interface | undetermined | shared_assessment | The R7 narrative describes returning a filtered FHIR bundle, supporting the intended restricted success response. The retained I4 threshold also assesses the outcome when a mandatory restriction cannot complete. The reviewed passages do not establish that failure outcome. Therefore I4 remains undetermined specifically for that condition. This does not mean the normal filtered response is undocumented or that baseline enforcement has been demonstrated to fail. | RequirementsAppendixB-refined(2).docx, Section A R7 \| RequirementsAppendixB-refined(2).docx, Tables A/C R7 | What architectural rule prevents unrestricted disclosure when a mandatory restriction cannot complete? |
| I5-AUDIT | interface | undetermined | shared_assessment | The audit interaction is named, but the required event contents are unclear. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | What audit event does C6 send to C5? |
| STATE-POLICY | state | supported | shared_assessment | Appendix A lists C4.2 as the Policy Registry; actual storage is not verified. | Appendix_A_corrected(1).docx, Table A-0 |  |
| STATE-CONSENT | state | supported | shared_assessment | Appendix A Section A.0 assigns current consent to C4.2, separately from C14 credentials. | Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |
| STATE-REQUEST | state | not_applicable | shared_assessment | Not needed in this one-request pilot. This does not prove the whole gateway is stateless. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 |  |
| C5-ENFORCEMENT-OUTCOME | behaviour | undetermined | shared_assessment | The documents do not clearly establish this extra audit detail. | RequirementsAppendixB-refined(1).docx, Section A R7 \| RequirementsAppendixB-refined(1).docx, Table C R7 | Does C5 record applied and blocked restrictions? |
| STATE-CONSENT-COORDINATION | state | not_applicable | shared_assessment | Not assessed: the selected request uses fixed consent; updates are outside scope. | r7_reference_assessment.json, assessment_scope: analyst-selected fixed-snapshot boundary \| Appendix_A_corrected(1).docx, Section A.0 consent-role clarification |  |

## Interpretation

Resolve open criteria through cited source review or an explicitly identified proposed design. A proposed contract can support a proposed variation; it does not establish historical baseline compatibility. Unknown state ownership should be assessed only where the selected behaviour requires retained state. ATAM alignment and operational experiment results remain separate from this coverage calculation.

Implementation assurance: not assessed. Source truth and assessor judgments are not automatically verified.

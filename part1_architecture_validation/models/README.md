# Models — inputs and recorded reviews

These files contain requirement models, architectural descriptions, candidate
links and recorded documentary judgments. They are inputs to the assessment
scripts. Generated coverage tables and reports belong in `../results/`.

Keep source statements, documentary inferences and modeling assumptions
distinguishable. A declaration in a JSON model is not independent evidence that
a running component implements it.

## What each file contains

| File | Purpose | Evidence or origin |
| --- | --- | --- |
| `requirements.json` | Solution-neutral capability goals for R1–R16. | Requirements Appendix B, Table C capability-goal column; analyst-formalized satisfaction rules are identified separately. |
| `components/C*.json` | Component inventory, behaviors, logical interfaces and state classification, with provenance notes where provided. | Appendix A Table A-0, requirement-flow descriptions and identified modeling interpretations. |
| `components/_order.json` | Component registry for loaders that use it. | Model-maintenance metadata; not evidence of availability or coverage. |
| `_conventions.json` | Shared rules for evidence, internal allocations, interfaces, state and optional components. | Declared modeling and review conventions. |
| `flows.json` | R7 participants, responsibilities, conceptual interactions, dependencies and branch notes. | Requirement narrative and runtime-flow descriptions, with derived conditions labeled. Dependencies are not a complete execution schedule. |
| `capability_mappings.json` | Candidate enforcement contributors and confirmation questions. | Analyst-created links with source references. These are not coverage verdicts or an exhaustive list of all flow prerequisites. |
| `r7_reference_assessment.json` | The selected scope, thresholds, judgments, rationales, evidence references and configuration overrides for 19 checks. | Recorded documentary review; independent review remains pending. |
| `refined_variations.json` | Four configurations and the documented C4*/C6* changes. | Appendix A's ATAM-derived inventory findings and target refinements. |

The source filename `RequirementsAppendixB-refined(2).docx` does not determine
configuration origin. Its R7 flow is treated as the original architecture
assessed by ATAM, as confirmed by the author. Appendix A's inventory findings
retain their ATAM-derived origin.

## How the files work together

Requirement goals remain independent of particular component names. Component
definitions describe candidate architectural contributions rather than assigning
requirement coverage.

Flows, capability mappings and the assessment connect requirement, capability,
component and interaction identifiers. They serve different purposes:

- The flow describes required cooperation and identifies derived modeling choices.
- The mappings explain why a candidate behavior is relevant to a capability.
- The assessment records whether source evidence meets each declared threshold.
- The runner selects the recorded configuration-specific or shared judgments
  and aggregates their coverage. It does not derive documentary truth from names.

The R7 coverage runner directly reads `r7_reference_assessment.json` and
`refined_variations.json`. Requirements, components, flows and mappings support
the upstream review and structural checks; they are not independently executed
by that runner.

## Current R7 assessment boundary

The pilot covers one authenticated request with fixed policy and consent.
Authentication and patient binding are preconditions. Consent changes,
persistent sessions and performance are outside the selected flow.

There are currently **19 checks**:

- **15 direct criteria**, including two not applicable to this fixed-snapshot scope.
- **3 supplementary audit criteria**, excluded from direct R7 coverage.
- **1 C6.6-specific diagnostic**, also excluded from direct coverage.

I4 includes the outcome when a mandatory restriction cannot complete. This is
an explicitly derived acceptance condition requiring review, not an asserted
baseline failure-handling mechanism. The documented filtered success response
and the remaining failure-outcome uncertainty must be distinguished.

The C6.6 diagnostic records the reported availability of that specific mechanism.
It is separate from whether parent-component responsibilities are allocated.
Neither matching conceptual counts nor a named refinement establishes runtime
equivalence or unique refinement necessity.

## Editing and checking

Edit the source of the information rather than a generated result:

1. Keep capability IDs, component IDs, behavior IDs and interaction IDs aligned
   across the models when a genuine model change is needed.
2. Record verdicts and their source-based reasoning in the assessment JSON.
   Synchronize the corresponding thresholds and verdict columns in
   `../evidence/r7_criterion_derivation.csv`.
3. When adding a component, keep its file and the registry consistent where the
   component loader uses `components/_order.json`. Adding a component is not
   required merely to obtain a supported judgment.
4. Label candidate internal allocations and possible state associations.
   A logical interface name is not a production API schema. A logging role
   alone does not establish retained-state ownership.
5. Run the following from `part1_architecture_validation/`:

```bash
python check_traceability.py
python check_model_consistency.py
python make_derivation_md.py
python assess_reference_coverage.py
```

Structural checks establish identifier and recorded-data alignment. They do not
verify source truth, criterion completeness, implementation correctness or
independent-review completion. Regenerate outputs after changes to the inputs
they use; do not manually change generated totals.

## Archived work

The proposed contracts, proposed logical design and availability-profile
experiments are archived under `../Archives/`. They are not active model inputs
or prerequisites of the documentary coverage run. Passing their synthetic
examples does not establish baseline implementation or refinement necessity.

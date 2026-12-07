# Part 1 — Architecture validation (R7 documentary assessment)

Assess documentary support for the selected R7 flow and compare the baseline
with the C4*/C6* architectural refinements. Coverage is calculated from recorded
criterion reviews, not inferred from component names or proposed test passes.

## Scope and evidence threshold

The pilot covers one authenticated request with fixed policy and consent.
Authentication and patient binding are preconditions. Consent updates, active
session termination and S12 client-cache handling are outside this R7 pilot.
The result does not establish R7 coverage under changing-consent conditions.

At the conceptual reference-architecture level, a documented parent-component
responsibility or equivalent collective allocation can support the selected
behavior. A separately named subcomponent or exact production API is not
automatically required. Responsibility allocation, necessary interaction rules
and specific inventory/deployment findings remain separate judgments.

Under this threshold, baseline C4 obligation preparation is supported as an
explicit documentary inference from its policy/consent evaluation and
obligation-producing role. This does not establish algorithm correctness or
runtime implementation. Independent review remains pending.

## Active run

Python 3.9+, standard library only. From this folder:

```bash
python assess_reference_coverage.py
```

From the repository root:

```bash
python part1_architecture_validation/assess_reference_coverage.py
```

The runner reads `models/r7_reference_assessment.json` and
`models/refined_variations.json`. Requirements, component files, flows,
capability mappings and evidence support the upstream review; this command
does not independently verify their truth or execute those components.

## Current recorded results

These figures reflect the recorded C4-preparation reassessment under the
parent-component allocation threshold. They are documentary judgments, not
measured implementation results. Rerun the assessment after changing judgments;
this README snapshot is not recalculated automatically.

```text
baseline        : undetermined (9 supported, 0 unsupported, 4 unresolved)
C4_star_only    : undetermined (9 supported, 0 unsupported, 4 unresolved)
C6_star_only    : undetermined (10 supported, 0 unsupported, 3 unresolved)
C4_C6_star      : undetermined (10 supported, 0 unsupported, 3 unresolved)
```

Compare configurations using the same criteria and architectural thresholds.
There are 15 unique direct criteria: 13 applicable and two not applicable in each
configuration. The threshold revision changes a judgment, not the criterion set.

C4* now has the same supported-check count as baseline: C4.4 makes internal
preparation allocation explicit, while the baseline C4 responsibility is already
accepted at the declared threshold. C6* supports one additional allocation check
concerning the recorded gateway minimization omission. Shared meaning, scope
preservation and final-release questions remain unresolved.

Baseline C6+C15 collective enforcement remains undetermined because the reviewed
sources have not reconciled the documented enforcement duties with the specific
C6.6 gateway-allocation omission. The revised counts do not establish a new
functional capability, verified runtime enforcement or unique refinement
necessity. Remaining unresolved judgments still require threshold/evidence review.

## Outputs

| File in `results/` | Purpose |
| --- | --- |
| `reference_criterion_assessment.csv` | Selected judgments, scope, rationale and evidence for every configuration. |
| `reference_component_coverage.csv` | Each component's contribution from mandatory direct-R7 checks only. |
| `reference_capability_coverage.csv` | Coverage of the two R7 capabilities. |
| `reference_requirement_coverage.csv` | Overall documentary coverage within the selected scope. |
| `reference_supporting_flow_coverage.csv` | Supporting audit, separate from direct coverage. |
| `reference_diagnostic_findings.csv` | Specific allocation observations, separate from direct coverage. |
| `atam_comparison.csv` | Recorded interpretation against ATAM; not automatic independent gap discovery. |
| `r7_reference_architecture_report.md` | Combined report and baseline capability/responsibility/interaction/state presentation. |

Only mandatory direct checks determine direct component and requirement coverage.
Shared checks count once at requirement level; component counts overlap.
Diagnostic findings and supporting audit remain separate.

## Evidence and structural checks

- `evidence/` records criterion derivation and supporting reasoning.
- `r7_baseline_sufficiency_review.md` records the remaining baseline questions.
- `check_model_consistency.py` and `check_traceability.py` are additional
  structural checks, not runtime prerequisites of the coverage command.
  Confirm their requirement selection and mapping assumptions before reusing
  them with combined R7/R2 models. Structural success is not proof of source
  truth, interface adequacy or implementation correctness.
- Preserve the actual assessor origin and independent-review status when
  updating the recorded judgments.

## Archived experimental work

The proposed logical design, contract examples, availability-profile experiments
and their earlier comparison tools are archived under `Archives/`. They are not
part of the active run sequence or active configuration list. Earlier model
test counts and full-within-model outcomes remain historical evidence about
those examples, not documentary support for the baseline architecture.

The previous README is preserved at
[`Archives/r7_workflow_before_cleanup_20261206_201525_530212/README.md`](Archives/r7_workflow_before_cleanup_20261206_201525_530212/README.md).

## Part 2 handoff

Read [the current collaborator handoff](docs/COLLABORATOR_HANDOFF.md).
Part 2 requires a bounded executable flow, explicit assumptions, functional
verification, workload/resource parameters and complete-flow measurements.
This documentary assessment performs no performance simulation.

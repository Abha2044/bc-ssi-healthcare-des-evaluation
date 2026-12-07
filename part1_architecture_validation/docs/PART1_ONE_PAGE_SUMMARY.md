# BC–SSI healthcare architecture — Part 1 at a glance

**Purpose:** Use **R7 (need-to-know access)** as a pilot to evaluate (1.1) requirement–component coverage and (1.2) baseline/refined variations, then decide what to evaluate in Part 2.

```mermaid
flowchart TD
  A[Appendix B: R7] --> B[Map C4, C6, C15 and supporting C5]
  B --> C[Evaluate 14 direct R7 checks]
  C --> D[Identify I2/I3/I4 as unresolved]
  D --> E[Appendix A: G2/G3 suggest C4* and C6*]
  E --> F[Test proposed I2/I3/I4 contracts]
  F --> G[Compare baseline and refined with SAME rules]
  G --> H[Decide Part 2 scenarios and metrics]
```

| Evidence | What we found | Meaning |
|---|---|---|
| **Documentary coverage - 1.1 and 1.2** | Baseline and C4*-only: **9 supported, 4 unresolved, 2 N/A**; C6*-only and combined: **10 supported, 3 unresolved, 2 N/A** | Overall R7 coverage remains **undetermined**; necessity of the named refinements is not established. |
| **Proposed I2–I4 contracts** | **10/10** selected logical tests passed | Proposed design supports **11/11 applicable direct criteria**; not a tested real gateway |
| **1.2 Controlled comparison** | With both mechanisms assumed available: **8/8 baseline = 8/8 refined** | Refinement names alone do not improve the selected model |
| **Sensitivity scenario** | If baseline preparation/enforcement are **assumed unavailable**: baseline **3/8**, refined **8/8** | **Conditional** advantage only; assumptions are **not** measured outages |

**Key terms:** C4 prepares policy obligations; C6 enforces restrictions; C15 supports scoped FHIR data. G2 motivates dedicated C4.4 obligation handling; G3 motivates operationalizing C6.6 minimization. I2 = common obligation semantics; I3 = shared authorized scope; I4 = safe final disclosure. C5 audit completeness remains separate and unresolved.

**Where to go next** (the repository `README.md` lists the full reading order):
1. `evidence/r7_criterion_derivation.md` — why the checks were defined.
2. `results/r7_main_component_requirement_comparison.md` — main baseline/refinement mapping.
3. `results/r7_controlled_comparison.md` — controlled assumptions and experimental outputs.

**For Part 2:** Agree on scenarios, requirement/component/gap mapping, baseline-versus-refined implementation assumptions, and measurable metrics *before* implementing tests or DES. Part 1 is functional/documentary; it does **not** measure latency, uptime or reliability.

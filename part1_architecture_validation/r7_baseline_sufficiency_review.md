# R7 Baseline Sufficiency Review

**Question:** Can the existing reference-architecture components **collectively support R7** without necessarily adding C4.4 or C6.6?

**Scope:** One authenticated request with fixed policy and consent. This evaluates **architecture documentation**, not running software.

**Sources used:** The supplied *Artifact 3 traceability appendix* (R7 description, Table A R7/R8, Table C R7, and Table B) and the baseline component inventory **Table A-0** supplied earlier. **These are the available baseline sources; this review does not assume there are others.**

## 1. What is already documented?

| Responsibility | Documented evidence | Assessment |
|---|---|---|
| Make need-to-know decision | C4 is the Policy Engine (R7 narrative; Table C) | **Supported responsibility** |
| Return restrictions with decision | C4 returns permit/deny plus obligations (R7 narrative; Table A R7; Table C) | **Supported responsibility** |
| Enforce decision | C6 is assigned enforcement (Table C) | **Supported responsibility** |
| Apply masking/filtering | C6 handles masking/filtering; C15 supports authorized filtering (Table A R7/R8; Table C) | **Supported responsibilities** |
| Coordinate restrictions through release | I2 (C4→C6), I3 and I4 (C6↔C15) lack sufficient architectural detail about shared meaning, scope preservation and final release | **Undetermined** |

## 2. Can C4.1 + C4.3 cover obligations without C4.4?

**Evidence:** Table C says C4 returns decisions and obligations. Table A-0 lists C4.1 Policy Evaluator, C4.2 Policy Registry and C4.3 Decision API; **C4.4 is absent**.

**Finding:** C4 policy/consent evaluation and returning applicable obligations together support preparation responsibility at the parent-component level under the declared threshold. This is a documentary inference, not verification of the internal selection algorithm or runtime implementation.

**Preparation allocation: Supported at the conceptual responsibility level (documentary inference).** A separately named C4.4 is not required under this threshold. Communication and enforcement adequacy are separate checks. Independent review remains pending.

### C4 preparation (Level 2) versus I2 response (Level 3)

| Check | What it asks | What the sources establish | Baseline verdict |
|---|---|---|---|
| **C4-OBLIGATIONS-PREPARATION** (Level 2) | Who is responsible for selecting/preparing the applicable restrictions? | The documented C4 evaluation and obligation-producing role supports parent-component preparation allocation under the declared threshold; internal algorithm correctness is not established. | **Supported — documentary inference; independent review pending** |
| **I2-RESPONSE** (Level 3) | How are the restrictions communicated and understood across C4→C6? | The R7 narrative and Table C identify the decision-plus-obligations exchange, but do not adequately establish shared restriction meanings or handling when an obligation cannot be applied. | **Undetermined** |


## C6 collective enforcement and I3/I4 interactions

| Level | Check | Evidence | Finding |
|---|---|---|---|
| Level 2 | C6-OBLIGATIONS-COLLECTIVE-ALLOCATION | Table C assigns masking/filtering to C6 and filtering support to C15. Table A-0 identifies C15.4 but reports C6.6 is not allocated to gateway instances. | Undetermined: sufficient collective enforcement allocation is not established. |
| Level 3 | I3-SCOPE | The R7 narrative describes scoped FHIR retrieval and C6/C15 responsibilities. | Undetermined: sufficient coordination of authorized scope is not established. |
| Level 3 | I4-DATA | The R7 narrative describes returning a filtered FHIR bundle. | Undetermined: preservation of every applicable restriction through final release is not sufficiently established. |

### Interpretation

These checks examine different architectural concerns:

- **Level 2:** Whether existing components collectively provide disclosure-enforcement responsibility.
- **Level 3 (I3):** Whether authorized scope is communicated and preserved.
- **Level 3 (I4):** Whether all applicable restrictions are preserved through final disclosure.

The missing C6.6 allocation remains a separate unsupported diagnostic. Its absence alone does not establish that the whole R7 capability is missing.


**Why both checks matter:** Level 2 concerns *preparing* the restrictions within the architecture; Level 3 concerns *communicating and interpreting* them between components. These are different architectural questions. Neither verdict requires implementation-level API fields or proves the baseline software fails.



## 3. Can C6 + C15.4 cover restrictions without C6.6?

**Evidence:** Table A R7/R8 and Table C assign masking/filtering to C6 and filtering to C15. Table A-0 lists C15.4 Authorization Filter but reports that **C6.6 is not allocated to gateway instances**.

**Findings:**

- **Specific C6.6 allocation: Unsupported** (documented missing allocation).
- **Alternative C6 + C15.4 sufficiency: Undetermined.** The available descriptions do not establish that C15.4 or another existing element can cover every applicable obligation, including field masking, and ensure it remains applied before release.

If both masking and filtering are required for a request, **both must be covered**.


## Comparison with ATAM Findings

### G2 — Obligation Handling (C4.4)

**ATAM finding:** The baseline lacks a dedicated C4.4 Obligation Handler.

**Completeness findings:**
- C4 obligation-return responsibility: Supported.
- C4 obligation-preparation allocation: Supported as a documentary inference under the declared parent-component threshold.
- C4–C6 interaction (I2): Undetermined.
- C4* gives the accepted preparation role a named internal provider, C4.4; it adds no preparation-support count over baseline. I2 remains undetermined.

**Interpretation:** The assessment qualifies G2: baseline preparation allocation is already supported at the declared architectural level. C4.4 makes internal allocation explicit; missing baseline preparation functionality and the unique necessity of C4.4 are not established.

### G3 — Data Minimization (C6.6)

**ATAM finding:** C6.6 is not allocated to the gateway instances in the baseline.

**Completeness findings:**
- C6 enforcement responsibility: Supported.
- Collective C6+C15 enforcement allocation: Undetermined.
- C6.6-specific allocation: Unsupported (diagnostic).
- C6* explicitly adds C6.6 allocation, but I3 and I4 remain undetermined.

**Interpretation:** The completeness assessment preserves the specific G3 allocation finding while showing that complete R7 enforcement and the sufficiency of alternative arrangements remain unresolved.


### R7 Completeness–ATAM Comparison Matrix

| Architectural concern | ATAM finding | Completeness assessment | Interpretation |
|---|---|---|---|
| C4 obligation preparation | G2: C4.4 Obligation Handler absent | Preparation allocation supported at parent-component level as a documentary inference | Named internal allocation becomes explicit; a missing baseline preparation capability is not established |
| C6 disclosure enforcement | G3: C6.6 gateway allocation absent | Specific allocation unsupported; C6+C15.4 sufficiency undetermined | G3 allocation finding retained, but capability absence not established |
| C4–C6 communication (I2) | Related to obligation handling | Undetermined shared semantics and failure handling | Additional documentary uncertainty |
| C6–C15 scope (I3) | Related to data minimization | Undetermined scope coordination | Additional documentary uncertainty |
| Final disclosure (I4) | Related to enforcement | Undetermined preservation of restrictions through release | Additional documentary uncertainty |

### Research Interpretation

The assessment supports the documented R7 roles, including C4 preparation allocation as a documentary inference under the declared threshold. Collective disclosure-enforcement allocation and I2-I4 interaction adequacy remain undetermined. This is documentary support, not verified runtime correctness.

Unlike checking for specific ATAM-recommended subcomponents, the requirement-driven assessment examines whether existing architectural arrangements can collectively satisfy R7.

The findings qualify G2 and preserve the specific G3 allocation issue. I2, I3, and I4 identify further documentation uncertainties; these are not confirmed new architectural gaps.

Because the assessment uses ATAM-informed baseline evidence, this pilot demonstrates structured completeness assessment and comparison, not independent gap discovery.


### Overall Comparison

The requirement-based assessment distinguishes documented responsibilities, specific missing allocations, and unresolved collective sufficiency or interactions.

The findings qualify the earlier ATAM results but do not independently rediscover G2 or G3, because this pilot uses ATAM-informed architectural evidence.


## 4. What do the PoC results tell us?

The appendix reports that Walt.id had no full R7 PDP/ABAC/FHIR-layer filtering, and Credo mainly relied on SMART scopes. Its convergence matrix relates these limits to G2/G3.

**These are observations about the PoCs, not proof that the conceptual reference architecture lacks every corresponding responsibility.** They explain the earlier concerns but do not settle collective baseline sufficiency.

## 5. Conclusion — what can we do with only these sources?

**We can complete the documentary review now. We do not need to search for documents that do not exist.**

- **Supported:** High-level C4, C6 and C15 responsibilities, including C4 preparation allocation under the declared threshold. The preparation finding is a documentary inference; independent review is pending.
- **Unsupported:** The specific C6.6 gateway allocation is documented as missing.
- **Undetermined:** Collective C6+C15 enforcement allocation and I2-I4 adequacy. C4.4 unique necessity is not established; that question is separate from the supported parent-component preparation role.

The **current recorded direct R7 baseline assessment** reports **9 supported, 0 unsupported, 4 undetermined, 2 N/A -> overall undetermined**. C4 obligation preparation is supported as a documentary inference under the declared parent-component allocation threshold. Independent review remains pending. The missing C6.6 allocation remains a **separate unsupported diagnostic**, excluded from direct capability counts. The assessment JSON and Python outputs provide these totals.

**Next action:** Apply the same Level 2/Level 3 distinction to **C6+C15.4** (collective allocation) and **I3/I4** (scope and release interactions). Then compare the documented findings with ATAM G2/G3, distinguishing confirmed allocation omissions from unresolved collective sufficiency. No JSON or Python changes are needed unless this evidence review justifies a different criterion or verdict.

**Research limitation:** This is an ATAM-informed documentary assessment, not independent rediscovery of G2/G3 or proof of runtime correctness.

## Threshold revision record

C4 preparation changed from undetermined to supported after clarification of the parent-component allocation threshold. This reassesses the existing documentary evidence; it is not a new implementation result or an independent review. No criterion was added. C6 collective-enforcement and I2-I4 uncertainties were preserved. Previous text is retained in the updater backup.

# AISA Competency Standard

**AI Structural Architect — 専門能力標準**

| Field | Value |
|---|---|
| Specification | AISA |
| Version | 0.1.0 |
| Status | Draft |
| Publisher | Kazene Research Institute |
| Document Type | Normative Competency Standard |

## 1. Purpose

This standard defines the seven professional competencies of
AI Structural Architects and the observable evidence expected
at each competency maturity level.

Competence is demonstrated through structural design decisions,
their rationale, relevant evidence, and the ability to identify
and respond to limitations.

It is not determined solely by titles, programming proficiency,
publication counts, repository counts, or AI-generated scores.

This standard elaborates Sections 7, 15, and 16 of the
[Core Specification](../specs/aisa-v0.1.md).

## 2. Competency Framework

| ID | Competency | Japanese Name | Primary Domain |
|---|---|---|---|
| C01 | Objective Analysis | 目的・要求分析 | D01 |
| C02 | Structural Design | 構造設計 | D02 |
| C03 | Boundary Design | 権限境界設計 | D03 |
| C04 | Resource Governance | 推論資源設計 | D04 |
| C05 | Coordination Design | 協調・通信設計 | D05 |
| C06 | Safety and Recovery | 安全・停止・回復設計 | D06 |
| C07 | Structural Validation | 構造検証・監査 | D07 |

Primary domain mappings are not exclusive. A design decision
or deliverable MAY demonstrate multiple competencies.

Competencies MUST be evaluated independently.

## 3. Maturity Levels

| Level | Designation | General Capability |
|---|---|---|
| L0 | Observer | Understands and explains basic structural concepts |
| L1 | Practitioner | Analyzes and modifies existing structures |
| L2 | Designer | Produces independent structural specifications |
| L3 | Architect | Integrates structures and governs complex boundaries |
| L4 | Research Architect | Investigates new structural principles and validation methods |

A claimed level MUST be supported by evidence appropriate
to that level and competency.

L1 through L3 require the relevant lower-level foundational
capabilities. L4 requires relevant L0–L3 foundations and
research-oriented evidence within the assessed competency.

L4 does not imply superiority in every operational context,
and does not require proof of a world-first discovery.

An unassessed competency MUST remain unassessed. It MUST NOT
be represented as L0.

Independent design at L2 means accountable authorship and
the ability to explain and defend structural decisions.
It does not prohibit AI assistance, collaboration, or review.

## 4. C01 — Objective Analysis

### Definition

The ability to translate legitimate human objectives into
explicit requirements, constraints, exclusions, priorities,
and verifiable acceptance conditions.

### Evidence Expectations

- Objective and requirement specifications.
- Explicit non-goals and constraints.
- Rationale for resolving conflicting requirements.
- Traceability from objectives to acceptance criteria.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains differences between objectives, requirements, constraints, and non-goals |
| L1 | Identifies ambiguity or conflict in existing requirements and proposes corrections |
| L2 | Produces a coherent objective specification with exclusions and measurable or reviewable acceptance criteria |
| L3 | Reconciles multiple stakeholder objectives, documents trade-offs, and manages requirement changes |
| L4 | Investigates and evaluates new methods for objective decomposition, question analysis, or requirement validation |

### Representative Deliverables

A01 — Structural Specification

A06 — Validation Criteria and Test Specification

## 5. C02 — Structural Design

### Definition

The ability to define components, relationships, dependencies,
interfaces, and constraints that allow a system to fulfill
its intended objectives.

### Evidence Expectations

- Structural specifications and component models.
- Interface and dependency descriptions.
- Documented alternative designs and trade-offs.
- Structural revision and failure analysis records.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Identifies components, interfaces, dependencies, and structural constraints |
| L1 | Analyzes an existing structure and proposes a justified modification |
| L2 | Produces a coherent independent structural specification addressing applicable requirements |
| L3 | Integrates multiple structures while resolving dependency, compatibility, and change-management conflicts |
| L4 | Investigates and evaluates new structural patterns, representations, or design methodologies |

### Representative Deliverables

A01 — Structural Specification

A02 — Coordination and Communication Protocol

## 6. C03 — Boundary Design

### Definition

The ability to define and evaluate authority, permissions,
prohibitions, responsibility, human oversight, and escalation
conditions within AI systems.

### Evidence Expectations

- Authority boundary models.
- Permission and prohibition matrices.
- Approval, delegation, and revocation rules.
- Boundary violation and escalation scenarios.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains the distinction between capability, authority, and responsibility |
| L1 | Identifies missing or excessive permissions in an existing design |
| L2 | Designs explicit permission, prohibition, approval, and revocation boundaries |
| L3 | Integrates authority boundaries across multiple actors or systems and resolves conflicts without unauthorized expansion |
| L4 | Investigates and evaluates new boundary models, authorization structures, or boundary verification methods |

### Representative Deliverables

A03 — Authority Boundary Model

A05 — Safety and Termination Specification

A07 — Structural Audit Report

## 7. C04 — Resource Governance

### Definition

The ability to allocate, monitor, and constrain reasoning
resources in proportion to objectives, risks, and required
quality while preserving mandatory safety controls.

### Evidence Expectations

- Reasoning budgets with explicit units and limits.
- Resource measurement and allocation methods.
- Exhaustion, degradation, and escalation rules.
- Resource efficiency and quality trade-off analysis.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains reasoning budgets, resource constraints, and quality trade-offs |
| L1 | Analyzes an existing budget and identifies avoidable consumption or missing limits |
| L2 | Designs measurable resource limits, monitoring, and exhaustion behavior without bypassing mandatory controls |
| L3 | Coordinates resource allocation across models, agents, or tasks and evaluates competing demands |
| L4 | Investigates and evaluates new resource allocation, reasoning reuse, or efficiency measurement methods |

### Representative Deliverables

A04 — Reasoning Resource Model

A06 — Validation Criteria and Test Specification

## 8. C05 — Coordination Design

### Definition

The ability to specify how components, models, agents, and humans
communicate, delegate responsibilities, coordinate activities,
and handle failures within authorized boundaries.

### Evidence Expectations

- Communication and coordination protocols.
- Message formats, interaction sequences, and interfaces.
- Delegation and escalation rules.
- Failure-handling and coordination termination scenarios.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains component roles, communication, delegation, and coordination |
| L1 | Identifies coordination failure or ambiguity in an existing workflow |
| L2 | Produces a protocol defining interactions, delegated scope, and failure-handling behavior |
| L3 | Integrates multiple coordination structures and resolves synchronization, dependency, and authority conflicts |
| L4 | Investigates and evaluates new distributed coordination or protocol validation methods |

### Representative Deliverables

A02 — Coordination and Communication Protocol

A03 — Authority Boundary Model

## 9. C06 — Safety and Recovery

### Definition

The ability to identify foreseeable structural risks and
design prevention, containment, interruption, termination,
and authorized recovery mechanisms.

### Evidence Expectations

- Risk and failure scenario analysis.
- Stop conditions and containment specifications.
- Recovery points and restart authorization rules.
- Documented residual risks and irreversible effects.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains failure containment, termination, reversibility, and recovery |
| L1 | Identifies missing stop conditions or unsafe recovery assumptions in an existing design |
| L2 | Designs risk-appropriate containment, interruption, termination, and recovery constraints |
| L3 | Integrates safety and recovery structures across interacting systems and evaluates cascading failures |
| L4 | Investigates and evaluates new safety, containment, or recovery design and validation methods |

### Representative Deliverables

A05 — Safety and Termination Specification

A06 — Validation Criteria and Test Specification

A07 — Structural Audit Report

A design-only assessment MUST NOT be represented as verification
of the safety of a deployed system.

## 10. C07 — Structural Validation

### Definition

The ability to establish validation criteria, evaluate
structural claims against appropriate evidence, identify
limitations, and document findings and corrective actions.

### Evidence Expectations

- Explicit validation criteria and test specifications.
- Positive and negative test results.
- Traceability between claims, evidence, and findings.
- Review reports, counterexamples, and corrective action records.

### Maturity Criteria

| Level | Observable Capability |
|---|---|
| L0 | Explains the differences between a claim, evidence, validation, and authorization |
| L1 | Reviews existing tests and identifies unsupported claims or missing coverage |
| L2 | Designs validation criteria, relevant tests, and evidence requirements and interprets results within scope |
| L3 | Integrates multiple validation methods, evaluates conflicting evidence, and manages cross-system review limitations |
| L4 | Investigates and evaluates new validation methodologies, structural metrics, or falsification methods |

### Representative Deliverables

A06 — Validation Criteria and Test Specification

A07 — Structural Audit Report

Successful schema or CI validation alone MUST NOT be interpreted
as proof of operational safety or professional competence.

## 11. Competency–Deliverable Mapping

The following mapping identifies representative evidence sources.

| Competency | Representative Deliverable IDs |
|---|---|
| C01 | A01, A06 |
| C02 | A01, A02 |
| C03 | A03, A05, A07 |
| C04 | A04, A06 |
| C05 | A02, A03 |
| C06 | A05, A06, A07 |
| C07 | A06, A07 |

The mapping is not exclusive.

An artifact MAY support multiple competencies if each claim
is justified separately.

Artifact type or quantity alone does not establish the claimed
competency or maturity level.

## 12. Evidence Quality

An assessment MUST evaluate the relevance and adequacy of
available evidence, rather than merely count artifacts.

Evidence SHOULD be evaluated for:

- Relevance to the claimed competency and maturity level.
- Traceability to a specific artifact and version.
- Clarity of the holder's individual contribution.
- Quality of rationale and treatment of alternatives.
- Explicit assumptions and known limitations.
- Reproducibility or reviewability where appropriate.
- Consistency with applicable safety and ethical requirements.

Proposed designs, implemented structures, experimental results,
and verified findings MUST be distinguished.

A research-oriented claim MAY be supported by a documented
negative result, provided that the method, observations,
limitations, and conclusions are appropriately evidenced.

## 13. Assessment Procedure

A competency assessment SHOULD follow this sequence:

1. Identify the competency and scope.
2. State the proposed maturity level.
3. Locate relevant design and evidence artifacts.
4. Identify the holder's contribution and AI assistance.
5. Evaluate evidence against the applicable maturity criteria.
6. Identify gaps, contradictions, and unresolved limitations.
7. Record the outcome, rationale, scope, and evaluator.
8. Reassess when material evidence changes.

If evidence cannot be examined or is insufficient, the
assessment MUST NOT assert a supported maturity level.

An unsupported claim MAY be retained as a clearly identified
proposal or review finding outside the portfolio's supported
assessment entries.

## 14. Human–AI Collaboration

AI assistance MAY be used in analysis, drafting, design,
implementation support, counterexample generation, and review.

The use of AI does not automatically disqualify a competency claim.

The holder MUST be able to explain material design decisions,
identify assumptions and limitations, and respond to relevant
questions about the claimed competency.

Material AI contribution SHOULD be documented.

AI-generated assessments alone MUST NOT establish the holder's
professional competence.

## 15. Review and Independence

Self-assessment MAY be used for education, reflection,
and portfolio development.

Self-assessment MUST NOT be represented as independent review.

For a reviewed competency claim, the review record MUST identify
the evaluator, evaluation scope, evidence, rationale, and limitations.

Where independence is required, the evaluator MUST be independent
of the claim in accordance with the applicable review arrangement.

AISA v0.1.0 does not establish a central credentialing authority
or require a specific external certification provider.

## 16. Competency Profile

A competency profile consists of separate maturity claims
for the seven competency areas.

Illustrative profile:

| Competency | Demonstrated Level |
|---|---|
| C01 | L3 |
| C02 | L2 |
| C03 | L2 |
| C04 | L3 |
| C05 | L1 |
| C06 | L1 |
| C07 | Not assessed |

This is a fictional illustration, not an assessment of a real person.

A profile MUST NOT automatically convert an unassessed
competency to L0 or include it as a numerical zero.

AISA v0.1.0 does not define an aggregate competency score
or universal professional rank.

The profile MUST NOT grant authority to deploy, operate,
or modify AI systems.

## 17. Machine-Readable Representation

The canonical competency registry is:

`registry/competencies.json`

It MUST contain exactly C01 through C07 with unique identifiers.

Each competency definition MUST conform to the core specification
and include the following fields:

| Field | Requirement |
|---|---|
| id | Valid competency identifier |
| name | English competency name |
| description | Competency definition |
| evidence_expectations | Nonempty list of observable evidence expectations |

The corresponding definition schema is:

`schemas/competency.schema.json`

Maturity levels are defined in:

`registry/maturity-levels.json`

The machine-readable portfolio assessment uses the fields
established in Core Specification Section 16.4:

- competency_id
- maturity_level
- design_id
- evidence_artifact_ids
- rationale

Each assessment entry MUST refer to an existing competency,
maturity level, design, and at least one artifact in that design.

Review metadata and additional assessment records MAY be
documented in associated deliverables and evidence artifacts.

An unassessed competency is represented by the absence of
an assessment claim, not by an additional maturity identifier.

Schema and reference validation do not evaluate the substantive
quality of the evidence or independently establish maturity.

## 18. Assessment Continuity

Competency profiles are snapshots of demonstrated capability
within the recorded scope and available evidence.

Profiles SHOULD be revised when material evidence is corrected,
withdrawn, superseded, or contradicted.

Prior assessment records SHOULD remain identifiable where
appropriate, subject to privacy and retention obligations.

A previous level MUST NOT override newly established limitations
in the scope of an updated assessment.

## 19. Scope and Limitations

This standard defines a reference model for evidence-oriented
professional competency assessment.

It does not establish:

- Accredited professional certification.
- Mandatory employment qualifications.
- Universal rankings or aggregate scores.
- Automatic competency recognition through CI.
- Legal or organizational authority.
- Guaranteed operational safety.

The maturity criteria in v0.1.0 are proposed evaluation rubrics.
Their reliability and consistency across evaluators require
further empirical evaluation.

---

**AISA Competency Standard v0.1.0 — Draft**

Kazene Research Institute

> Competence is demonstrated through evidence.
> Capability does not imply authority.

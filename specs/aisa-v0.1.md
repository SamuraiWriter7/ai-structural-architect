# AISA v0.1 — Core Specification

**AI Structural Architect (AISA)**

AI構造設計者 — 職業定義・構造設計・適合要件

| Field | Value |
|---|---|
| Specification ID | AISA |
| Version | 0.1.0 |
| Status | Draft |
| Publisher | Kazene Research Institute |
| Category | Occupational Reference Specification |

## 1. Purpose and Scope

AISA defines the professional role, design domains, competencies,
responsibilities, principles, deliverables, and validation requirements
of AI Structural Architects.

This specification applies to structural design activities involving
AI models, agents, external knowledge, tools, resources, and human
governance, regardless of implementation technology.

AISA is an independent reference framework. It is not an accredited
qualification, a licensing system, or a guarantee of operational safety.

## 2. Normative Language

MUST and MUST NOT indicate mandatory conformance requirements.
SHOULD and SHOULD NOT indicate recommendations whose exceptions
require documented justification. MAY indicates optional behavior.

Requirements apply within the declared scope of a conformance claim.
They do not independently create legal or contractual obligations.

## 3. Professional Definition

An AI Structural Architect is a professional who designs the
composition, relationships, reasoning resources, authority boundaries,
coordination protocols, termination conditions, and validation criteria
of AI systems in accordance with human-defined objectives, and evaluates
their structural validity, safety, and sustainability.

The role addresses the conditions under which intelligence operates,
rather than the unconditional maximization of intelligence.

AI構造設計者とは、人間の目的に基づき、AIシステムの構成、
関係性、推論資源、権限境界、協調規約、停止条件および
検証基準を設計し、その構造の妥当性、安全性、持続可能性を
評価する専門職である。

## 4. Terminology

| Term | Definition |
|---|---|
| Structure | Components, relationships, constraints, and governing rules of a system |
| Objective | A legitimate, human-defined intended outcome |
| Authority | Permission to perform a specified action under defined conditions |
| Capability | Technical or professional ability, independent of permission |
| Reasoning resource | Allocated computational, temporal, monetary, or other measurable reasoning capacity |
| Design decision | A documented selection affecting system structure |
| Evidence | An identifiable artifact or observation supporting an assessment |
| Validation | Evaluation against explicit criteria within a defined scope |
| Authorization | A decision by a legitimate accountable actor permitting an action |
| Portfolio | A traceable collection of design records and competency assessments |

Capability, authority, validation, and authorization MUST NOT be
treated as interchangeable.

## 5. Specification Architecture

AISA separates the following normative dimensions:

- D01–D07: structural design domains.
- C01–C07: professional competencies.
- P01–P07: professional principles.
- A01–A07: representative deliverables.
- L0–L4: competency maturity levels.

These identifier families have distinct meanings and MUST NOT
be substituted for one another.

## 6. Structural Design Domains

| ID | Domain | Required Design Consideration |
|---|---|---|
| D01 | Objective Structure | Objectives, constraints, exclusions, acceptance conditions |
| D02 | System Structure | Components, relationships, dependencies, interfaces |
| D03 | Authority Structure | Permissions, prohibitions, approval, oversight |
| D04 | Resource Structure | Allocation, limits, measurement, exhaustion behavior |
| D05 | Coordination Structure | Communication, delegation, failure handling |
| D06 | Safety Structure | Containment, interruption, termination, recovery |
| D07 | Validation Structure | Criteria, evidence, verification, review |

A structural design MUST address all seven domains.

A domain MAY be inapplicable to a particular design, provided that
the reason is recorded and no mandatory safety or oversight
requirement is bypassed.

## 7. Professional Competencies

| ID | Competency | Observable Capability |
|---|---|---|
| C01 | Objective Analysis | Translate objectives into requirements and acceptance conditions |
| C02 | Structural Design | Specify components, dependencies, interfaces, and alternatives |
| C03 | Boundary Design | Define and review permissions, responsibility, and escalation |
| C04 | Resource Governance | Allocate, monitor, and constrain reasoning resources |
| C05 | Coordination Design | Define protocols, delegation, communication, and failure handling |
| C06 | Safety and Recovery | Design containment, stopping, and recovery conditions |
| C07 | Structural Validation | Establish criteria, evaluate evidence, and document limitations |

The detailed competency standard defines evidence expectations.

Competency assessments MUST be scoped to the individual competency.
A competency claim MUST NOT be inferred solely from a professional
title, repository count, publication volume, or AI-generated score.

## 8. Professional Principles

| ID | Principle | Normative Commitment |
|---|---|---|
| P01 | Objective First | Define legitimate objectives before significant design commitments |
| P02 | Structure First | Establish relationships and constraints before implementation commitments where feasible |
| P03 | Explicit Boundaries | Make authority, responsibility, prohibitions, and escalation explicit |
| P04 | Necessary and Sufficient Intelligence | Use resources proportionate to objectives and risks without sacrificing mandatory safety or quality |
| P05 | Verifiability | Identify validation criteria, evidence, and unresolved uncertainty |
| P06 | Reversibility | Support interruption, modification, withdrawal, and recovery where feasible |
| P07 | Human Sovereignty | Retain legitimate human authorization and accountable governance |

The [Charter](../CHARTER.md) establishes the foundational principles.
The ethics standard elaborates their professional application.

A principle MUST NOT be used to override another mandatory
requirement. In particular, resource efficiency MUST NOT override
safety, and human authorization MUST NOT bypass applicable constraints.

## 9. Responsibility and Authority

Each design MUST identify accountable human decision-makers or
institutions and distinguish the following functions:

- Structural design.
- Implementation.
- Validation.
- Authorization.
- Operation.
- Oversight.

One person MAY perform multiple functions when appropriate.

Conflicts of interest MUST be disclosed. Where independent review
is required, the designer MUST NOT substitute self-review for it.

AI MAY propose, analyze, or assist with validation within its
authorized scope. AI MUST NOT independently expand that scope.

Design responsibility alone does not confer deployment authority.
Actual legal and contractual obligations remain outside this specification.

## 10. Structural Design Requirements

| ID | Domain | Requirement |
|---|---|---|
| SR01 | D01 | Document objectives, exclusions, constraints, and acceptance conditions |
| SR02 | D02 | Identify components, relationships, dependencies, and relevant interfaces |
| SR03 | D03 | Specify permitted and prohibited actions, approval conditions, and accountable actors |
| SR04 | D04 | Define relevant resource limits, units, monitoring, and limit-exhaustion behavior |
| SR05 | D05 | Define applicable communication, delegation, and failure-handling rules |
| SR06 | D06 | Identify foreseeable risks and define containment, stop conditions, and recovery constraints |
| SR07 | D07 | Define validation criteria, evidence requirements, and review limitations |
| SR08 | All | Record material design decisions, assumptions, unresolved risks, and revision history |
| SR09 | All | Distinguish proposals, implemented behavior, and verified findings |
| SR10 | D03, D06 | Separate technical capability from legitimate authorization and identify irreversible actions |

Each applicable requirement MUST be addressed by an identifiable
design record or referenced deliverable.

Where a domain is not applicable, its justification MUST be
recorded. SR08 and SR09 are always applicable.

A documented requirement is not evidence that the corresponding
control has been implemented successfully.

## 11. Reasoning Resource Governance

Resource design SHOULD use measurable budgets appropriate
to the task, such as:

- Tokens or inference calls.
- Elapsed time or execution duration.
- Monetary cost.
- Energy or compute consumption, where measurable.

The resource unit, measurement method, limit, and exhaustion
behavior MUST be explicit for each declared budget.

When a resource limit is reached, the system MUST NOT silently
expand the budget or bypass mandatory controls.

Permitted responses MAY include reducing optional work, using
validated reusable assets, pausing, safe termination, or requesting
additional authorization.

## 12. Safety and Termination

A structural design MUST identify:

- Conditions requiring interruption or escalation.
- The actor or mechanism authorized to stop execution.
- The scope of stopping and containment.
- Recovery and restart authorization conditions.
- Known irreversible effects.
- Residual risks and limitations.

For consequential external actions, authorization and critical
safety controls SHOULD be enforced independently of unrestricted
AI-generated output.

A stopped or revoked activity MUST NOT resume merely because
an AI component proposes resumption.

## 13. Design Lifecycle

```mermaid
flowchart TD
    A[Human Objectives] --> B[Requirements]
    B --> C[Structural Design]
    C --> D[Design Review]
    D --> E{Design Accepted?}
    E -->|No| C
    E -->|Yes| F[Authorized Implementation]
    F --> G[Implementation Validation]
    G --> H{Evidence Meets Criteria?}
    H -->|No| C
    H -->|Yes| I{Deployment Authorized?}
    I -->|No| J[Hold]
    J --> I
    I -->|Yes| K[Operation and Monitoring]
    K -->|Revision Needed| C
    K -->|Stop Condition| L[Safe Termination]
```

This lifecycle is a reference model, not a mandated waterfall process.

Acceptance of a design does not imply acceptance of implementation.
Successful validation does not imply authorization to deploy.

For deployed systems, monitoring and stopping mechanisms MUST remain
available independently of the ordinary review cycle.

## 14. Professional Deliverables

| ID | Deliverable | Minimum Purpose |
|---|---|---|
| A01 | Structural Specification | Describe objectives, structure, constraints, and decisions |
| A02 | Coordination and Communication Protocol | Define interaction and delegation rules |
| A03 | Authority Boundary Model | Describe permissions, prohibitions, and oversight |
| A04 | Reasoning Resource Model | Define limits, units, allocation, and exhaustion behavior |
| A05 | Safety and Termination Specification | Define prevention, containment, stop, and recovery |
| A06 | Validation Criteria and Test Specification | Define acceptance criteria and verification methods |
| A07 | Structural Audit Report | Record review scope, findings, evidence, and limitations |

A01–A07 are deliverable types, not seven mandatory physical files.

One artifact MAY fulfill multiple deliverable types if traceability
is preserved. Applicable requirements MUST be covered regardless
of the number of artifacts.

## 15. Competency Maturity Model

| Level | Designation | Demonstrated Capability |
|---|---|---|
| L0 | Observer | Understands basic structural concepts |
| L1 | Practitioner | Analyzes and modifies existing structures |
| L2 | Designer | Produces independent structural specifications |
| L3 | Architect | Integrates structures and governs complex boundaries |
| L4 | Research Architect | Investigates new structural principles and validation methods |

Maturity MUST be assessed separately for each competency.

An unassessed competency MUST NOT be represented as L0.
L0 is itself a demonstrated level.

L4 describes research-oriented capability, not universal
superiority over other practitioners.

No maturity level confers operational authority, employment
eligibility, or professional certification.

## 16. Machine-Readable Reference Model

Version values in JSON MUST use the string "0.1.0".
The Git release tag is v0.1.0.

### 16.1 Registries

The canonical registry locations are:

| Path | Identifier Family |
|---|---|
| registry/competencies.json | C01–C07 |
| registry/principles.json | P01–P07 |
| registry/maturity-levels.json | L0–L4 |

Each registry MUST use unique identifiers and definitions
consistent with this specification.

### 16.2 Competency Record

The competency schema describes a competency definition
with the following required fields:

| Field | Meaning |
|---|---|
| id | A valid C-series identifier |
| name | English competency name |
| description | Competency definition |
| evidence_expectations | Nonempty list of observable evidence expectations |

### 16.3 Structural Design Record

A structural design record has these required fields:

| Field | Meaning |
|---|---|
| schema_version | AISA schema version |
| record_type | Literal "structural_design" |
| design_id | Unique design identifier within the portfolio |
| title | Design title |
| objective | Intended outcome |
| accountable_party | Identifiable responsible human or institution |
| domains | Seven domain entries |
| deliverables | List of referenced artifacts |
| limitations | Known limitations and unresolved risks |
| status | draft, proposed, or reviewed |

Each domain entry MUST include domain_id, applicability,
and description. Applicability is applicable or not_applicable.
The description records design decisions or the justification
for non-applicability.

Deliverable entries MUST identify artifact_id, deliverable_type,
and reference. Artifact identifiers MUST be unique within a
design. References MAY be repository paths or stable external
identifiers.

The status reviewed indicates review activity, not conformity,
operational safety, or approval to deploy.

### 16.4 Portfolio Record

A portfolio record has these required fields:

| Field | Meaning |
|---|---|
| schema_version | AISA schema version |
| record_type | Literal "architect_portfolio" |
| portfolio_id | Unique portfolio identifier in the evaluated dataset |
| holder | Holder identifier or name |
| designs | Nonempty list of structural design records |
| assessments | List of competency assessment entries |

Each assessment MUST include competency_id, maturity_level,
design_id, evidence_artifact_ids, and rationale.

The assessment MUST reference an existing design and one or
more artifacts in that design.

An assessment is a documented claim supported by references,
not an automatically verified professional qualification.

An empty assessments list is permitted and means that the
portfolio does not yet claim competency maturity.

The portfolio schema MUST support both standalone structural
design records and portfolio records as distinct record types.

### 16.5 Evidence and Privacy

Referenced evidence SHOULD identify its version and review scope
where applicable.

Portfolio records SHOULD distinguish individual contributions,
AI assistance, and external contributions.

Sensitive evidence MAY remain access-restricted. Its omission
or restricted availability MUST NOT be misrepresented as
independent verification.

## 17. Automated Validation

The v0.1.0 validator MUST check the following:

| ID | Check |
|---|---|
| V01 | Required repository files exist |
| V02 | JSON files parse and schemas are valid |
| V03 | Applicable records conform to their JSON Schemas |
| V04 | Registry IDs are unique and match the defined identifier sets |
| V05 | Each design contains D01–D07 exactly once |
| V06 | Design and artifact IDs are unique within their declared scopes |
| V07 | Assessment competency and maturity IDs exist in the registries |
| V08 | Assessment design and evidence references resolve within the portfolio |
| V09 | Valid examples are accepted and invalid examples are rejected |
| V10 | Invalid example rejection is attributable to its expected rule |

The following files define the initial test fixtures:

- examples/structural-design.json
- examples/architect-portfolio.json
- examples/invalid-portfolio.json

The invalid portfolio SHOULD be syntactically and schema-valid
but contain an unresolved assessment evidence reference,
so that V08 is tested independently of syntax and schema checks.

CI MUST fail if a required positive example is rejected or an
expected negative example is accepted.

CI validates repository and record consistency only. It cannot
establish the truth, quality, or sufficiency of external evidence.

## 18. Conformance Boundaries

AISA distinguishes three forms of evaluation:

| Scope | Meaning |
|---|---|
| Record conformance | A record satisfies applicable schema and semantic checks |
| Structural review | A reviewer evaluates design requirements and supporting evidence |
| Competency assessment | A documented evaluation of an individual's capability in a specified area |

These evaluations MUST NOT be conflated.

A conformance statement MUST identify the specification version,
evaluated scope, evidence, evaluator, result, and limitations.

No v0.1.0 conformance result constitutes professional certification,
legal compliance, deployment authorization, or universal safety assurance.

## 19. Specification Governance

The Charter establishes AISA's mission and foundational principles.

Detailed normative authority is organized as follows:

1. This core specification.
2. Applicable competency, responsibility, ethics, and deliverable standards.
3. Normative registries and schemas.
4. Informative documentation and examples.
5. README.

Conflicts MUST be documented and resolved through versioned revisions.
Lower-level components MUST NOT silently override higher-level requirements.

## 20. Version Boundary

Version 0.1.0 establishes:

- Occupational definition.
- Seven domains, competencies, principles, and deliverable types.
- Competency maturity reference levels.
- Design requirements and responsibility boundaries.
- Machine-readable portfolio and competency records.
- Repository consistency validation.

The following remain outside the initial version:

- Accredited certification.
- Universal quantitative scoring.
- Automated verification of professional competence.
- External credential interoperability.
- Domain-specific safety certification.
- Compensation standards.
- Mandatory legal or organizational authority.

Further development requires documented evidence and critical review.

---

**AISA v0.1.0 — Draft**

Kazene Research Institute

> Capability does not imply permission.
> Validation does not imply authorization.
> Structure serves human objectives.

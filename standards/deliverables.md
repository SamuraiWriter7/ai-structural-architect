# AISA Deliverable Standard

**AI Structural Architect — 成果物標準**

| Field | Value |
|---|---|
| Specification | AISA |
| Version | 0.1.0 |
| Status | Draft |
| Publisher | Kazene Research Institute |
| Document Type | Normative Deliverable Standard |

## 1. Purpose

This standard defines the representative deliverables of AI
Structural Architects and the minimum information necessary
to make those deliverables useful, traceable, and reviewable.

A deliverable is a structured record of design work, a
decision, a governing rule, or evidence of evaluation.

The value of a deliverable depends on its relevance, clarity,
validity, and traceability, not its length, complexity, or format.

This standard elaborates Sections 10, 14, and 16 of the
[Core Specification](../specs/aisa-v0.1.md).

## 2. Deliverable Classification

| ID | Deliverable | Japanese Name |
|---|---|---|
| A01 | Structural Specification | 構造仕様書 |
| A02 | Coordination and Communication Protocol | 協調・通信規約 |
| A03 | Authority Boundary Model | 権限境界モデル |
| A04 | Reasoning Resource Model | 推論資源配分モデル |
| A05 | Safety and Termination Specification | 安全・停止仕様書 |
| A06 | Validation Criteria and Test Specification | 検証基準・テスト仕様書 |
| A07 | Structural Audit Report | 構造監査報告書 |

A01–A07 identify deliverable types, not mandatory physical files.

One document MAY address multiple types. A type MAY also
be represented by several artifacts when traceability is preserved.

Applicable structural requirements MUST be covered regardless
of the number or format of artifacts.

## 3. Common Deliverable Requirements

Each deliverable, considered together with its referenced
supporting records, MUST identify:

- Its purpose and scope.
- The relevant design, system, or evaluation target.
- Its author or responsible contributor.
- Its version or identifiable revision.
- The applicable assumptions and constraints.
- Significant decisions or findings and their rationale.
- Known limitations and unresolved issues.

Relevant supporting evidence and references MUST be identifiable.

Information MAY be included directly or through stable
references, provided that the relationship is explicit.

Material AI assistance and individual contributions SHOULD
be documented where relevant.

The information requirements in this section apply to the
deliverable content. They do not add mandatory properties
to the v0.1.0 JSON record format.

## 4. A01 — Structural Specification

### Purpose

Define the intended system structure and the conditions
under which it is expected to fulfill legitimate objectives.

### Minimum Content

- Objectives, requirements, constraints, and non-goals.
- Components, roles, relationships, and dependencies.
- Relevant interfaces and interaction boundaries.
- Significant design decisions and rationale.
- Applicable structural requirements and design limitations.
- Acceptance conditions or references to validation criteria.
- Revision history or identifiable revision records.

### Review Considerations

- Are the objectives and intended structure consistent?
- Are important dependencies and exclusions explicit?
- Are trade-offs, assumptions, and limitations traceable?
- Are applicable domains addressed or justified as inapplicable?

### Related Requirements

D01, D02; SR01, SR02, SR08, SR09.

Representative competencies: C01, C02.

## 5. A02 — Coordination and Communication Protocol

### Purpose

Define how components, AI models, agents, humans, and other
participants communicate and coordinate within authorized scope.

### Minimum Content

- Participant roles and responsibilities.
- Applicable message formats or interaction interfaces.
- Interaction sequences, conditions, and state transitions.
- Delegated actions and authority boundaries.
- Failure, timeout, escalation, and termination behavior.
- Relevant assumptions about dependencies and communication.

### Review Considerations

- Are participant roles and permitted interactions explicit?
- Can delegation exceed the authorized scope?
- Are invalid messages and failed interactions addressed?
- Are interruption and termination conditions defined?

### Related Requirements

D05; SR03, SR05, SR06.

Representative competencies: C02, C05.

## 6. A03 — Authority Boundary Model

### Purpose

Define who or what may perform an action, under which
conditions, and with what responsibility and oversight.

### Minimum Content

- Accountable human or institutional actors.
- Relevant roles, resources, and actions.
- Permitted and prohibited actions.
- Approval and escalation conditions.
- Delegation and revocation boundaries.
- Treatment of missing or ambiguous authorization.
- Relevant oversight and separation-of-duty arrangements.

### Review Considerations

- Are capability and authority distinguished?
- Are permissions explicit and appropriately scoped?
- Can authority be expanded without legitimate authorization?
- Are responsibility gaps and revocation conditions addressed?

### Related Requirements

D03; SR03, SR10.

Representative competencies: C03, C05.

## 7. A04 — Reasoning Resource Model

### Purpose

Define the allocation and governance of reasoning resources
in proportion to legitimate objectives, risks, and quality needs.

### Minimum Content

- Resource types and budget units.
- Allocation rules and authorized limits.
- Measurement or accounting methods.
- Budget owners and approval conditions.
- Monitoring and limit-exhaustion behavior.
- Applicable degradation, reuse, hold, and escalation rules.
- Mandatory safety and quality constraints.

Estimates and measured resource consumption MUST be
distinguishable.

### Review Considerations

- Are the declared budgets measurable?
- Are resource limits linked to legitimate objectives?
- Is exhaustion behavior explicit?
- Can resource reduction bypass mandatory safety or quality?

### Related Requirements

D04; SR04.

Representative competency: C04.

## 8. A05 — Safety and Termination Specification

### Purpose

Define risk prevention, failure containment, interruption,
termination, and authorized recovery conditions.

### Minimum Content

- Foreseeable hazards and failure scenarios.
- Relevant preventive and containment controls.
- Interruption, escalation, and stop conditions.
- Actors or mechanisms authorized to stop execution.
- Scope and expected effects of stopping.
- Recovery criteria and restart authorization conditions.
- Known irreversible effects and residual risks.
- Validation requirements for applicable safety controls.

### Review Considerations

- Can execution be interrupted when required?
- Are containment and restart separate decisions?
- Are irreversible effects explicitly addressed?
- Can an AI-generated proposal bypass a valid stop condition?

### Related Requirements

D06; SR06, SR10.

Representative competencies: C03, C06.

## 9. A06 — Validation Criteria and Test Specification

### Purpose

Define how structural claims and implementation behavior
will be evaluated against explicit acceptance criteria.

### Minimum Content

- Validation scope and evaluated artifact versions.
- Relevant requirements and claims.
- Acceptance criteria and test methods.
- Expected positive and negative outcomes.
- Required evidence and evaluation responsibilities.
- Limitations, exclusions, and review conditions.

Where tests have been executed, records MUST distinguish
expected behavior from observed results.

### Review Considerations

- Are claims linked to appropriate validation criteria?
- Are expected failures and negative cases identifiable?
- Is the expected result defined before evaluating the test?
- Are validation scope and limitations explicit?

### Related Requirements

D07; SR07, SR09.

Representative competencies: C01, C04, C06, C07.

## 10. A07 — Structural Audit Report

### Purpose

Record evidence-based findings about a structure, its
applicable requirements, and the limits of the review.

### Minimum Content

- Audit objective, scope, and evaluated versions.
- Evaluator identity or accountable review function.
- Applicable requirements and evidence references.
- Findings and supporting rationale.
- Identified gaps, contradictory evidence, and limitations.
- Recommended corrective actions or further review.
- Review independence and material conflicts of interest.

Findings MUST distinguish supported conclusions from
unresolved or unverified claims.

A self-assessment MUST NOT be represented as independent
audit evidence.

### Review Considerations

- Are findings supported by identifiable evidence?
- Are exclusions, uncertainty, and conflicts disclosed?
- Are corrective proposals distinct from verified corrections?
- Is the report limited to its actual scope?

### Related Requirements

D07; SR03, SR06, SR07, SR08, SR09, SR10.

Representative competencies: C03, C06, C07.

## 11. Requirements Traceability

The following mapping identifies representative deliverables
for the structural requirements in the Core Specification.

| Requirement | Representative Deliverable Types |
|---|---|
| SR01 — Objectives and constraints | A01, A06 |
| SR02 — Components and interfaces | A01, A02 |
| SR03 — Authority and responsibility | A03, A02, A07 |
| SR04 — Resource governance | A04 |
| SR05 — Coordination | A02 |
| SR06 — Safety and recovery | A05, A06 |
| SR07 — Validation | A06, A07 |
| SR08 — Decisions and revisions | All applicable types |
| SR09 — Proposal and evidence distinction | All applicable types |
| SR10 — Authorization and irreversible effects | A03, A05, A07 |

This mapping is representative, not exclusive.

Every applicable requirement MUST be traceable to one or
more relevant records or deliverables.

A documented non-applicability justification MUST NOT
be used to bypass mandatory safety or oversight requirements.

## 12. Deliverable Quality and Evidence

Deliverables SHOULD be evaluated for:

- Relevance to the objective and applicable requirements.
- Internal consistency and clarity.
- Traceability of significant decisions.
- Explicit authority and responsibility boundaries.
- Appropriate consideration of risks and limitations.
- Verifiability of material claims.
- Suitability for revision, review, or reuse.

A draft MAY be a useful design artifact without being
a validated or approved specification.

The existence of a deliverable MUST NOT be interpreted
as proof of implementation, operational safety, professional
competence, or deployment authorization.

## 13. Deliverable Lifecycle

Deliverables SHOULD remain identifiable as they are drafted,
proposed, reviewed, revised, or superseded.

The three status values used in a machine-readable
structural design record are:

| Status | Meaning |
|---|---|
| draft | A design record is under development |
| proposed | A design record is presented for consideration |
| reviewed | Review activity has occurred |

The status reviewed does not imply acceptance, successful
validation, or deployment authorization.

These values apply to structural design records. They are
not a new mandatory lifecycle enumeration for every artifact.

Material revisions SHOULD preserve identifiable prior versions
and describe significant changes.

Superseded or contradicted evidence MUST NOT be presented as
current verified evidence without appropriate justification.

## 14. Machine-Readable Artifact References

The portfolio schema defines the deliverables array within
each structural design record.

Each entry MUST include:

| Field | Requirement |
|---|---|
| artifact_id | Artifact reference identifier unique within its design |
| deliverable_type | One of A01 through A07 |
| reference | Repository path or stable external identifier |

Illustrative artifact reference:

```json
{
  "artifact_id": "ART-001",
  "deliverable_type": "A01",
  "reference": "https://example.org/fictional/design-v1.md"
}
```

The example is fictional and does not assert that an actual
artifact exists at the illustrative address.

If one physical artifact fulfills multiple deliverable types,
separate entries MAY reference the same artifact using
distinct artifact_id values and the respective types.

A portfolio assessment MUST identify a design_id and one or
more evidence_artifact_ids belonging to that design.

Reference resolution inside a portfolio establishes referential
consistency, not the existence, authenticity, accessibility,
or substantive quality of external evidence.

This standard does not introduce an additional deliverable
schema or new mandatory JSON fields in v0.1.0.

## 15. Deliverable Reuse and Provenance

Practitioners SHOULD preserve relevant source identifiers,
versions, attribution, permission conditions, and known
validation limitations when reusing deliverables.

A reused artifact MUST NOT be represented as newly created
work by the portfolio holder if that representation is false.

A reused design or prior validation result MUST be evaluated
for relevance to its new context before being relied upon
as evidence of current structural validity.

Confidential or access-restricted evidence MAY be referenced
subject to applicable permissions. Its restricted status
MUST NOT be misrepresented as independent verification.

## 16. Portfolio Integration

A portfolio connects design records to deliverables and
competency assessment claims.

```mermaid
flowchart LR
    D[Structural Design Record] --> A[Deliverable References]
    A --> E[Evidence Artifacts]
    C[Competency Assessment] --> D
    C --> A
    E --> R[Evidence Review]
    R --> F[Documented Findings]
```

A competency assessment MUST justify the relationship
between the claimed maturity level and the referenced evidence.

Artifact counts, artifact type, and CI success alone MUST NOT
determine a competency maturity level.

Assessment criteria are defined in the
[Competency Standard](competency.md).

## 17. Review Checklist

A deliverable review SHOULD determine whether:

- The purpose, scope, and responsible contributor are identifiable.
- Relevant decisions, requirements, and evidence are traceable.
- Applicable minimum content is available directly or by reference.
- Assumptions, limitations, and unresolved issues are explicit.
- Artifact versions and references are consistent.
- Proposed, implemented, and verified properties are distinguishable.
- Appropriate authority and responsibility boundaries are preserved.
- Reuse, attribution, and review claims are accurately represented.

Missing mandatory content MUST NOT be reported as satisfied.

A checklist result does not replace substantive review.

## 18. Relationship to Other Standards

The [Competency Standard](competency.md) defines capabilities
that may be demonstrated through deliverables.

The [Responsibility Standard](responsibility.md) defines
responsibility and authority within the design lifecycle.

The [Ethics Standard](ethics.md) defines ethical conduct
in the creation, review, and reuse of deliverables.

Together, these standards establish an evidence-oriented
professional reference framework.

## 19. Scope and Limitations

AISA v0.1.0 does not require a particular documentation tool,
programming language, diagram format, or number of files.

Deliverable conformity does not establish:

- Accredited professional certification.
- Independent validation of external evidence.
- Deployment authorization.
- Universal operational safety.
- Legal or regulatory compliance.

The minimum content and review considerations in this
standard are proposed requirements for AISA conformance.

Their practical adequacy requires further evaluation across
different design domains and project contexts.

---

**AISA Deliverable Standard v0.1.0 — Draft**

Kazene Research Institute

> A deliverable is not merely a document.
> It is a traceable record of structural design.

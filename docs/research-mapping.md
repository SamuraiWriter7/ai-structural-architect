# AISA — Research Mapping

**Kazene研究所の研究資産とAI構造設計者の職能体系**

| Field | Value |
|---|---|
| Specification | AISA |
| Version | 0.1.0 |
| Status | Draft |
| Publisher | Kazene Research Institute |
| Document Type | Informative Reference |

## 1. Purpose

This document provides an illustrative mapping between the
research themes of Kazene Research Institute and the
professional framework defined by AISA v0.1.0.

Its purpose is to organize existing research concepts,
specifications, protocols, and potential evidence into
a coherent structural design discipline.

The mapping is not a certification, independent audit,
or declaration that any research project satisfies all
AISA requirements.

## 2. Mapping Framework

AISA distinguishes three dimensions of professional work:

- **Design domains (D01–D07):** What is being designed.
- **Competencies (C01–C07):** What capabilities are demonstrated.
- **Deliverables (A01–A07):** What artifacts may contain evidence.

A single research project may address multiple domains,
exercise multiple competencies, and produce multiple
deliverable types.

The relationship is many-to-many.

```mermaid
flowchart LR
    R[Research project] --> D[Design domains]
    R --> A[Candidate deliverables]
    A --> E[Evidence and review]
    E --> C[Competency assessment]
    D --> C
    C --> P[Architect portfolio]
```

Mapping a research theme to a competency does not establish
that the competency has been demonstrated.

## 3. Research-to-Competency Matrix

The following entries are proposed conceptual mappings.
Deliverable identifiers indicate potential artifact types,
not confirmed completed or independently reviewed artifacts.

| Research theme | Structural focus | Domains | Competencies | Potential deliverables |
|---|---|---|---|---|
| Question-Centric AI | Human-defined objectives and constraints | D01, D03 | C01, C03 | A01, A03 |
| QEA — Question Epicenter Analysis | Question origins and objective analysis | D01, D07 | C01, C07 | A01, A06 |
| QRS — Question Rating System | Structured evaluation of questions | D01, D07 | C01, C07 | A01, A06 |
| Structural DNA / SAP — Structural Asset Protocol | Structural representation and reuse | D02, D07 | C02, C07 | A01, A06 |
| RTL — Reasoning Topology Lab | Reasoning topology and structural experiments | D02, D07 | C02, C07 | A01, A06 |
| RRG — Reasoning Resource Governance | Reasoning allocation and resource limits | D04 | C04 | A04, A06 |
| RRAP — Reasoning Resource Accounting Protocol | Resource measurement and accounting | D04, D07 | C04, C07 | A04, A06 |
| FSP — Fish Swarm Protocol | Bounded agent coordination and formation | D03, D05, D06 | C03, C05, C06 | A02, A03, A05 |
| RBA — Reasoning Battery Architecture | Reasoning modes, resource constraints, and safe transitions | D04, D06 | C04, C06 | A04, A05 |
| Zero-Type AI (零式AI) | Bounded operation and termination | D03, D06 | C03, C06 | A03, A05 |
| DIAP — Dialogic Introspection Audit Protocol | Observation and audit methodology | D07 | C07 | A01, A06 |
| RZIP | Reasoning skeletons and reuse | D02, D04 | C02, C04 | A01, A04 |
| RAS — Reasoning Asset Store | Reasoning asset lifecycle and verification | D02, D07 | C02, C07 | A01, A06 |
| PDB — Personal Digital Book | Model-independent knowledge access | D02, D03 | C02, C03 | A01, A03 |
| Royalty OS (印税OS) | Reference conditions, attribution, and value circulation | D03, D07 | C03, C07 | A01, A03, A06 |
| RCV Ledger | Traceability of reasoning and value circulation | D02, D07 | C02, C07 | A01, A06 |

An A07 Structural Audit Report may be produced when a
documented structural audit is actually conducted.
An audit methodology or protocol alone is not an audit report.

The matrix is non-exhaustive and may be revised as research
and its supporting evidence evolve.

## 4. Coverage of the Seven Design Domains

| Domain | Representative research themes |
|---|---|
| D01 — Objective Structure | Question-Centric AI, QEA, QRS |
| D02 — System Structure | RTL, Structural DNA, SAP, RAS, PDB, RZIP |
| D03 — Authority Structure | FSP, Zero-Type AI, PDB, Royalty OS |
| D04 — Resource Structure | RRG, RRAP, RBA, RZIP |
| D05 — Coordination Structure | FSP |
| D06 — Safety Structure | Zero-Type AI, FSP, RBA |
| D07 — Validation Structure | DIAP, RTL, RAS, QRS, RCV Ledger |

The presence of every domain in a research collection
indicates thematic coverage only.

It does not establish completeness or conformance
of any individual design.

## 5. Relationship to the Seven Principles

| Principle | Representative research applications |
|---|---|
| P01 — Objective First | Question-Centric AI, QEA |
| P02 — Structure First | Structural DNA, SAP, RTL |
| P03 — Explicit Boundaries | FSP, PDB, Royalty OS |
| P04 — Necessary and Sufficient Intelligence | RRG, RBA, RZIP |
| P05 — Verifiability | DIAP, QRS, RAS, RRAP |
| P06 — Reversibility | RBA, FSP, Zero-Type AI |
| P07 — Human Sovereignty | Question-Centric AI, Zero-Type AI, PDB |

These associations describe intended design orientations.
Each application must be evaluated against the actual
principle requirements and available evidence.

Resource optimization must not weaken mandatory safety controls,
and reversibility must not be assumed for irreversible actions.

## 6. Evidence and Research Status

Research concepts and evidence must remain distinguishable.

| Evidence description | What it can establish |
|---|---|
| Research proposal | A defined problem or hypothesis |
| Draft specification | A documented structural design |
| Schema validation result | Conformance to a machine-readable data structure |
| Semantic validation result | Satisfaction of specifically tested consistency rules |
| Experimental result | Observed behavior within stated test conditions |
| Independent review | Findings within a documented review scope |

These descriptions are informative, not additional
registry values or competency maturity levels.

A passing automated check does not establish real-world
safety, effectiveness, scientific validity, or
professional competence by itself.

## 7. From Research Asset to Professional Portfolio

A research asset may become candidate portfolio evidence
through the following process:

1. Identify the research objective and design scope.
2. Reference a specific artifact and its version.
3. Identify the applicable structural design domains.
4. Classify the artifact using the AISA deliverable types.
5. Document the individual's actual contribution,
   including human–AI collaboration where applicable.
6. Provide evidence, validation results, and known limitations.
7. Assess each relevant competency against its maturity criteria.
8. Record the assessment using the AISA portfolio schema.

Evidence should identify its source, version, contribution,
review status, scope, and limitations sufficiently for
another reviewer to understand the assessment.

A source reference alone is not evidence of authorship
or competence.

For illustrative records, see:

- [Structural design example](../examples/structural-design.json)
- [Architect portfolio example](../examples/architect-portfolio.json)

## 8. Professional Maturity and Research Boundaries

Research output volume, repository count, publication count,
and AI-generated content volume do not determine maturity.

L0–L4 are assessed independently for each competency
on the basis of relevant evidence.

Unassessed competencies remain unassessed.

Neither research activity nor an L4 assessment grants
operational authority, public accreditation, or a right
to certify other individuals.

AISA evaluates structural design capabilities;
it does not confer institutional recognition.

## 9. Research Integration

AISA offers a common professional framework through which
otherwise independent research initiatives can be understood
as contributions to AI structural design.

It does not replace their individual specifications,
merge their governance, or prescribe their implementation.

The research assets retain their individual provenance,
scope, versioning, and limitations.

The purpose of integration is shared understanding
and evidence-oriented professional development.

## 10. Related Documents

- [AISA Charter](../CHARTER.md)
- [Core Specification](../specs/aisa-v0.1.md)
- [Competency Standard](../standards/competency.md)
- [Responsibility Standard](../standards/responsibility.md)
- [Ethics Standard](../standards/ethics.md)
- [Deliverable Standard](../standards/deliverables.md)
- [Competency Registry](../registry/competencies.json)
- [Principle Registry](../registry/principles.json)
- [Maturity Level Registry](../registry/maturity-levels.json)
- [Portfolio Schema](../schemas/portfolio.schema.json)
- [Role Comparison](role-comparison.md)
- [Career Path](career-path.md)

---

Research becomes a professional foundation not through
its volume, but through its structure, traceability,
and verifiable evidence.

**Kazene Research Institute**

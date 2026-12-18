# AISA Responsibility Standard

**AI Structural Architect — 職業責任標準**

| Field | Value |
|---|---|
| Specification | AISA |
| Version | 0.1.0 |
| Status | Draft |
| Publisher | Kazene Research Institute |
| Document Type | Normative Responsibility Standard |

## 1. Purpose

This standard defines the responsibilities, authority boundaries,
decision ownership, handover obligations, and escalation conditions
of AI Structural Architects.

Its purpose is to prevent responsibility gaps, unauthorized
authority expansion, and the concentration of incompatible
functions without appropriate oversight.

It elaborates the [Charter](../CHARTER.md) and Sections 9–13
of the [Core Specification](../specs/aisa-v0.1.md).

This standard defines professional design responsibilities
for AISA conformance. It does not independently determine legal
liability, contractual obligations, or regulatory compliance.

## 2. Fundamental Distinctions

| Term | Meaning |
|---|---|
| Capability | Ability to perform an action |
| Authority | Legitimate permission to perform an action |
| Responsibility | Assigned obligation to perform a defined function |
| Accountability | Answerability for decisions and assigned obligations |
| Validation | Evaluation of claims against criteria and evidence |
| Authorization | Permission granted by an accountable authorized actor |

The following distinctions MUST be preserved:

- Capability does not imply authority.
- Design responsibility does not imply deployment authority.
- Validation does not imply authorization.
- Delegation does not erase the delegating actor's accountability.
- AI assistance does not transfer human accountability to AI.

Authority and responsibility MUST be documented together,
including their scope, conditions, limitations, and owner.

An actor MUST NOT assume authority merely because another
actor's responsibility has not been assigned.

## 3. Responsibility Functions

AISA distinguishes six responsibility functions.

| Function | Core Responsibility |
|---|---|
| Structural Design | Define and document objectives, structures, boundaries, resources, and validation requirements |
| Implementation | Implement authorized specifications and disclose material deviations |
| Validation | Evaluate claims against criteria, evidence, and declared scope |
| Authorization | Decide whether an action may proceed within legitimate authority |
| Operation | Execute, monitor, contain, and stop activities as authorized |
| Oversight | Review accountability, conflicts, boundaries, and governance arrangements |

These are functions rather than mandatory organizational positions.

A small project MAY assign multiple functions to one person.
Larger or higher-risk projects SHOULD assign distinct actors
where appropriate.

Regardless of organizational size, the functions MUST remain
distinguishable and conflicts of interest MUST be disclosed.

Where independent validation or oversight is required,
a person MUST NOT fulfill that requirement by reviewing
their own work.

## 4. Responsibility of the AI Structural Architect

Within an assigned design scope, the AI Structural Architect MUST:

- Clarify objectives, assumptions, exclusions, and constraints.
- Identify components, relationships, dependencies, and interfaces.
- Define legitimate permissions, prohibitions, and approval conditions.
- Define relevant reasoning resource limits and exhaustion behavior.
- Specify coordination, delegation, and escalation structures.
- Identify foreseeable structural risks and unresolved limitations.
- Define containment, termination, and recovery requirements.
- Establish validation criteria and evidence expectations.
- Record significant design decisions and their rationale.
- Communicate material design concerns to accountable decision-makers.
- Revise or withdraw unsupported design claims when evidence changes.

The architect SHOULD propose alternatives when the original
requirements cannot be satisfied within legitimate constraints.

The architect MUST distinguish the intended structure from
the implemented behavior of the system.

A specification is not, by itself, proof of implementation
or operational safety.

## 5. Limits of Design Authority

An AI Structural Architect does not automatically acquire
authority to:

- Approve deployment or production operation.
- Modify an external system.
- Expand permissions or resource budgets.
- Accept residual operational risks on behalf of other parties.
- Override mandatory safety constraints.
- Certify professional competence or legal compliance.
- Authorize actions outside the assigned design scope.

An architect MAY perform additional functions if legitimately
assigned and competent to perform them, subject to applicable
independence requirements.

Additional authority MUST be explicit and MUST NOT be inferred
from the architect's job title, competency maturity level,
or authorship of a specification.

Responsibility boundaries MUST NOT be used to conceal known
risks, misrepresent evidence, or avoid assigned obligations.

## 6. Responsibility Assignment

The accountable human decision-maker or institution MUST
ensure that applicable responsibility functions are assigned
before the corresponding activities begin.

A responsibility assignment SHOULD document:

- The responsible actor and function.
- The applicable system, task, and design version.
- The scope of permitted decisions and actions.
- Prohibited actions and applicable constraints.
- Approval and escalation conditions.
- Required evidence and review arrangements.
- Delegation, revocation, and termination conditions.

A party MAY be identified as an institution or authorized role
when a named individual is not appropriate, provided that the
actual decision-maker remains traceable.

Unassigned or ambiguous authority MUST NOT be treated as
permission to perform the affected action.

## 7. Lifecycle Responsibility Matrix

The following matrix is a reference assignment model.
Actual assignments MUST be documented for the specific project.

| Activity | Primary Function | Supporting Functions |
|---|---|---|
| Establish structural requirements | Structural Design | Authorization, Oversight |
| Prepare structural specification | Structural Design | Implementation, Validation |
| Review structural design | Validation | Structural Design, Oversight |
| Accept design for implementation | Authorization | Structural Design, Validation |
| Implement authorized specification | Implementation | Structural Design |
| Validate implementation | Validation | Implementation, Structural Design |
| Approve deployment | Authorization | Validation, Operation, Oversight |
| Execute and monitor | Operation | Implementation, Oversight |
| Investigate structural failure | Validation | Structural Design, Implementation, Operation |
| Define structural correction | Structural Design | Validation, Implementation |
| Authorize material changes or restart | Authorization | Validation, Operation |
| Review governance and accountability | Oversight | All relevant functions |

Primary responsibility does not mean exclusive participation.

The matrix does not override an emergency stop mechanism,
an authorized containment procedure, or an independent
review requirement.

## 8. Review and Authorization Gates

Design review, implementation validation, and deployment
authorization MUST be distinguishable decision points.

### 8.1 Design Review

Design review evaluates whether the proposed structure addresses
applicable objectives, requirements, boundaries, resources,
risks, and validation criteria.

Acceptance of a design does not establish that its controls
have been implemented.

### 8.2 Implementation Validation

Implementation validation evaluates the implemented system
against applicable design requirements and acceptance criteria.

Material deviations, incomplete tests, and unresolved risks
MUST be recorded.

Validation results MUST NOT be represented as covering
properties outside the actual evaluation scope.

### 8.3 Deployment Authorization

Deployment authorization is a decision by an accountable
actor with legitimate authority.

The decision MUST identify the authorized scope and applicable
conditions, including material limitations and residual risks.

Failed mandatory acceptance criteria or missing required
authorization MUST prevent deployment within the affected scope.

A review result, an AI recommendation, a successful test,
or a passed CI workflow alone MUST NOT grant deployment authority.

## 9. Handover and Traceability

When responsibility moves from one function or actor to another,
the handover MUST preserve relevant design context and limitations.

A handover record SHOULD include:

- The source and receiving functions or actors.
- The applicable design and artifact versions.
- The scope of responsibility and authority transferred.
- Relevant requirements and acceptance criteria.
- Known limitations and unresolved risks.
- Open issues, dependencies, and pending decisions.
- The receiving actor's acknowledgement and any conditions.

A handover MUST NOT be interpreted as transferring authority
beyond the scope legitimately granted.

Where acceptance is missing or the handover scope is disputed,
the affected activity MUST NOT proceed on the assumption
that responsibility has been transferred.

## 10. Escalation and Professional Objection

An architect MUST communicate material structural concerns
to the appropriate accountable actor.

Examples include:

- Missing or contradictory objectives.
- Unassigned responsibility or ambiguous authority.
- Unauthorized permission or resource expansion.
- Missing mandatory safety or termination controls.
- Insufficient validation evidence.
- Material implementation deviations.
- Unresolved risks outside the accepted scope.

The architect SHOULD recommend correction, additional review,
restricted operation, suspension, or rejection as appropriate.

When an assigned activity would exceed legitimate authority
or violate mandatory AISA requirements, the architect MUST
NOT approve or perform that activity under a claim of AISA
conformance.

An architect who lacks operational stopping authority
MUST escalate the concern through the applicable channels.
This does not confer permission to intervene without authority.

Escalation and refusal decisions SHOULD be documented.

## 11. Suspension, Termination, and Recovery

The structural design MUST identify:

- Conditions requiring interruption or escalation.
- The actor or mechanism empowered to stop execution.
- The scope of stopping and containment.
- Conditions for authorized recovery or restart.
- Known irreversible effects and residual risks.

Emergency containment MUST NOT depend solely on the availability
of the original structural designer or ordinary review process.

Where a stop condition is met, the authorized actor or mechanism
MUST apply the applicable containment or termination procedure.

A stopped or revoked activity MUST NOT resume solely because
an AI system proposes resumption.

Restart MUST satisfy applicable recovery criteria, current
authorization, and mandatory safety constraints.

Evidence of the incident, stopping action, and recovery decision
SHOULD be preserved when feasible and permitted.

## 12. Human–AI Responsibility Boundary

AI MAY assist with:

- Requirement analysis and decomposition.
- Structural proposals and specification drafting.
- Resource allocation recommendations.
- Coordination and protocol analysis.
- Identification of risks and counterexamples.
- Test generation and bounded validation support.
- Documentation and review assistance.

AI MUST operate within its authorized scope.

AI MUST NOT independently grant itself additional authority,
approve its own unrestricted deployment, or override a valid
revocation or stop condition.

For consequential external actions, authorization and critical
safety controls SHOULD be enforced independently of unrestricted
AI-generated output.

An AI-generated proposal or review MUST NOT be represented as
an accountable human decision.

The person or institution responsible for an authorized
decision remains accountable for that decision, even where
AI contributed to the analysis or execution.

## 13. Changes and Structural Revisions

Material structural changes MUST be recorded and evaluated
against applicable requirements before authorization.

A change is material when it can affect objectives, interfaces,
authority, resource constraints, safety, termination conditions,
or validation scope.

The change process SHOULD identify:

- The proposed change and rationale.
- Affected components and responsibilities.
- New or modified permissions and resource limits.
- Effects on existing safety controls and evidence.
- Required revalidation and authorization.
- Transition, withdrawal, or recovery arrangements.

Previously granted authorization MUST NOT be presumed to
cover a material change outside its original scope.

A revision to a specification does not automatically modify
the deployed system or its operating permissions.

## 14. Conflicts of Interest and Independent Review

Material conflicts of interest MUST be disclosed.

An actor MAY perform multiple functions if the arrangement
remains appropriate to the project's risk and complexity.

Where independent review is required, the review MUST NOT be
performed solely by the actor whose work is under evaluation.

AI assistance with review MAY support the process, but merely
using a second AI model does not establish human or
organizational independence.

Independent review SHOULD be sought when the system has
significant external effects, complex dependencies, or
unresolved structural risks that warrant it.

An oversight arrangement SHOULD provide a route for concerns
that cannot be resolved within the ordinary reporting structure.

## 15. Evidence and Responsibility Records

Significant design, review, authorization, and handover
decisions MUST be traceable within their declared scope.

Relevant records SHOULD preserve:

- The responsible human or institutional actor.
- The decision or action and its scope.
- The artifact or specification version.
- Supporting evidence and decision rationale.
- Known limitations and residual risks.
- Relevant approval, rejection, or revocation information.

Material AI contributions SHOULD be distinguishable from
accountable human decisions.

Records MUST respect applicable confidentiality, privacy,
access permissions, and retention requirements.

Unavailable or restricted evidence MUST NOT be represented
as independently verified.

## 16. Relationship to Competency and Deliverables

Responsibility assignment MUST NOT be derived automatically
from competency maturity levels.

An L4 Research Architect does not automatically possess
greater operational authority than an L1 Practitioner.

Representative evidence of responsibility design includes:

| Deliverable | Responsibility Evidence |
|---|---|
| A01 | Objectives, decisions, scope, and design ownership |
| A02 | Coordination, delegation, and escalation rules |
| A03 | Authority assignments, permissions, and prohibitions |
| A04 | Resource budget ownership and approval boundaries |
| A05 | Stop, containment, and recovery responsibilities |
| A06 | Validation scope, criteria, and reviewer responsibilities |
| A07 | Findings, accountability gaps, and corrective actions |

Responsibility information MAY be distributed across these
deliverables if traceability and consistency are preserved.

The structural design record's accountable_party field and
relevant domain descriptions and deliverable references
support machine-readable responsibility documentation.

This standard does not introduce additional mandatory JSON
fields or a separate responsibility schema in v0.1.0.

## 17. Responsibility Review Checklist

A responsibility review SHOULD examine the following questions.

| Question | Related Core Requirements |
|---|---|
| Are accountable actors and legitimate objectives identified? | SR01, SR03 |
| Are interfaces and dependencies assigned appropriately? | SR02 |
| Are permissions, prohibitions, and escalation explicit? | SR03, SR10 |
| Are resource limits and approval boundaries defined? | SR04 |
| Are delegation and coordination responsibilities documented? | SR05 |
| Are stop and recovery responsibilities established? | SR06 |
| Are validation scope, criteria, and evidence identified? | SR07 |
| Are decisions, assumptions, and revisions traceable? | SR08 |
| Are proposed, implemented, and verified states distinguished? | SR09 |
| Are validation and deployment authorization separate? | SR03, SR07, SR10 |

Unresolved mandatory requirements MUST NOT be reported as satisfied.

Checklist completion alone does not establish the quality
of underlying evidence or the safety of an operational system.

## 18. Scope and Limitations

This standard defines the responsibility boundaries of
AI structural design within the AISA framework.

It does not establish:

- Universal legal liability.
- Exclusive professional jurisdictions.
- Automatic operational authority.
- Mandatory organizational hierarchies.
- Accredited professional certification.
- Guaranteed safety or regulatory compliance.

Actual assignments depend on the project, applicable
obligations, contracts, and organizational arrangements.

An assignment under this standard does not replace any
applicable external obligation.

---

**AISA Responsibility Standard v0.1.0 — Draft**

Kazene Research Institute

> Responsibility must be traceable.
> Authority must be bounded.
> Validation must not be mistaken for authorization.

# Changelog

All notable changes to the AI Structural Architect (AISA)
reference framework are documented in this file.

Version numbers follow Semantic Versioning (MAJOR.MINOR.PATCH).
Pre-1.0 versions are subject to revision through research,
critical review, and documented feedback.

## [Unreleased]

No changes recorded.

## [0.1.0]

Initial public reference specification for AI Structural
Architect (AISA), developed by Kazene Research Institute.

### Added

#### Foundational Specification

- Professional charter and occupational definition.
- Core specification defining AI structural design as a
  discipline focused on objectives, structures, boundaries,
  reasoning resources, coordination, safety, and validation.
- Seven design domains (D01–D07).
- Seven professional competencies (C01–C07).
- Seven guiding principles (P01–P07).
- Seven representative deliverable types (A01–A07).
- Five competency maturity levels (L0–L4), assessed separately
  for each competency rather than as a universal rank.

#### Professional Standards

- Competency standard with observable evidence expectations.
- Responsibility standard defining authority and accountability
  boundaries.
- Ethics standard emphasizing human sovereignty, transparency,
  proportionate resource use, and responsible design.
- Deliverable standard defining representative professional
  artifacts and their expected contents.

#### Machine-Readable Reference Model

- Competency, principle, and maturity level registries.
- JSON Schema Draft 2020-12 competency definition schema.
- JSON Schema Draft 2020-12 structural design and architect
  portfolio schema.
- Evidence references connecting competency assessments to
  design records and artifacts.

#### Reference Examples

- Valid standalone structural design example.
- Valid architect portfolio example using fictional test data.
- Schema-valid negative portfolio example containing an
  intentionally unresolved evidence reference (ART-999).

#### Documentation

- Comparison with related AI and architectural roles.
- Evidence-oriented career and professional development path.
- Illustrative mapping of Kazene Research Institute research
  themes to AISA domains, competencies, principles, and
  potential deliverables.

#### Automated Validation

- Python-based repository and record validator.
- GitHub Actions workflow for push, pull request, and manual
  validation.
- Required file, JSON syntax, and schema checks.
- Registry identifier and domain completeness checks.
- Design, portfolio, and artifact identifier uniqueness checks.
- Competency, maturity level, and evidence reference checks.
- Positive and negative fixture validation.
- Verification that the negative fixture is rejected for its
  intended semantic violation (V08).

### Validation Status

- GitHub Actions validation passed, as reported during
  release preparation.
- Two positive fixtures accepted.
- The negative fixture rejected for its intended unresolved
  evidence reference.
- The validation scope is repository and record consistency.

### Scope and Limitations

AISA v0.1.0 is an independent professional reference
specification, not an accredited certification program,
official occupational classification, or licensing framework.

This version does not establish:

- Automated verification of professional competence.
- Universal competency scores or professional rankings.
- Legal compliance or operational safety certification.
- Deployment authorization.
- External credential interoperability.
- Compensation or employment standards.

Research mappings and illustrative portfolio records do not
constitute verified professional qualifications.

## Version Policy

- MAJOR: incompatible changes to the reference framework.
- MINOR: backward-compatible additions to the framework.
- PATCH: corrections and backward-compatible clarifications.

During the 0.x research phase, incompatible changes may occur
and must be identified explicitly in the changelog.

## Publisher

Kazene Research Institute

> Structure before implementation.
> Purpose before performance.
> Human governance before autonomous authority.

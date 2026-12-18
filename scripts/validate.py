#!/usr/bin/env python3
"""AISA v0.1.0 repository and record consistency validator."""

import json
from copy import deepcopy
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError, ValidationError


ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.0"

COMPETENCY_IDS = {f"C{i:02d}" for i in range(1, 8)}
PRINCIPLE_IDS = {f"P{i:02d}" for i in range(1, 8)}
DOMAIN_IDS = {f"D{i:02d}" for i in range(1, 8)}
LEVEL_IDS = {f"L{i}" for i in range(5)}

REQUIRED_FILES = (
    "README.md",
    "CHARTER.md",
    "specs/aisa-v0.1.md",
    "standards/competency.md",
    "standards/responsibility.md",
    "standards/ethics.md",
    "standards/deliverables.md",
    "registry/competencies.json",
    "registry/principles.json",
    "registry/maturity-levels.json",
    "schemas/competency.schema.json",
    "schemas/portfolio.schema.json",
    "examples/structural-design.json",
    "examples/architect-portfolio.json",
    "examples/invalid-portfolio.json",
    "docs/role-comparison.md",
    "docs/career-path.md",
    "docs/research-mapping.md",
    "scripts/validate.py",
)

POSITIVE_EXAMPLES = (
    "examples/structural-design.json",
    "examples/architect-portfolio.json",
)

NEGATIVE_EXAMPLE = "examples/invalid-portfolio.json"


class CheckError(Exception):
    """A failed validation rule."""

    def __init__(self, rule, message):
        self.rule = rule
        self.message = message
        super().__init__(f"[{rule}] {message}")


def require(condition, rule, message):
    if not condition:
        raise CheckError(rule, message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def load_json(relative_path):
    try:
        return json.loads(
            (ROOT / relative_path).read_text(encoding="utf-8"),
            object_pairs_hook=unique_object,
            parse_constant=reject_constant,
        )
    except (OSError, UnicodeError, ValueError) as exc:
        raise CheckError("V02", f"{relative_path}: {exc}") from exc


def check_files():
    missing = [
        path for path in REQUIRED_FILES
        if not (ROOT / path).is_file()
    ]
    require(not missing, "V01", "Missing files: " + ", ".join(missing))
    print("[PASS] V01 Required files")


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def text_list(value):
    return (
        isinstance(value, list)
        and bool(value)
        and all(nonblank(item) for item in value)
    )


def check_schema(schema, path):
    require(
        isinstance(schema, dict)
        and schema.get("$schema")
        == "https://json-schema.org/draft/2020-12/schema",
        "V02",
        f"{path}: expected Draft 2020-12 schema",
    )
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise CheckError("V02", f"{path}: {exc.message}") from exc


def validate_schema(record, validator, label):
    try:
        validator.validate(record)
    except ValidationError as exc:
        raise CheckError(
            "V03",
            f"{label}: {exc.json_path}: {exc.message}",
        ) from exc


def check_registry(document, key, expected_ids):
    require(
        isinstance(document, dict)
        and document.get("schema_version") == VERSION,
        "V04",
        f"{key}: invalid registry version or structure",
    )

    entries = document.get(key)
    require(isinstance(entries, list), "V04", f"{key}: expected list")

    ids = []
    for entry in entries:
        require(
            isinstance(entry, dict)
            and all(nonblank(entry.get(field))
                    for field in ("id", "name", "description")),
            "V04",
            f"{key}: invalid registry entry",
        )
        ids.append(entry["id"])

        if key == "principles":
            require(
                text_list(entry.get("commitments")),
                "V04",
                f"{entry['id']}: missing principle commitments",
            )

    require(
        len(ids) == len(set(ids)),
        "V04",
        f"{key}: duplicate identifiers",
    )
    require(
        set(ids) == expected_ids,
        "V04",
        f"{key}: incorrect identifier set",
    )

    if key == "maturity_levels":
        require(
            text_list(document.get("assessment_rules")),
            "V04",
            "maturity_levels: missing assessment rules",
        )

    return set(ids)


def validate_design(design):
    design_id = design["design_id"]
    domains = [entry["domain_id"] for entry in design["domains"]]

    require(
        len(domains) == len(DOMAIN_IDS)
        and set(domains) == DOMAIN_IDS,
        "V05",
        f"{design_id}: D01-D07 must appear exactly once",
    )

    artifacts = [
        entry["artifact_id"] for entry in design["deliverables"]
    ]

    require(
        len(artifacts) == len(set(artifacts)),
        "V06",
        f"{design_id}: duplicate artifact_id",
    )

    return set(artifacts)


def validate_record(record, competency_ids, level_ids):
    """Perform semantic checks on a schema-valid record."""

    if record["record_type"] == "structural_design":
        validate_design(record)
        return

    design_map = {}

    for design in record["designs"]:
        design_id = design["design_id"]
        require(
            design_id not in design_map,
            "V06",
            f"Duplicate design_id: {design_id}",
        )
        design_map[design_id] = validate_design(design)

    for assessment in record["assessments"]:
        competency = assessment["competency_id"]
        level = assessment["maturity_level"]
        design_id = assessment["design_id"]

        require(
            competency in competency_ids,
            "V07",
            f"Unknown competency_id: {competency}",
        )
        require(
            level in level_ids,
            "V07",
            f"Unknown maturity_level: {level}",
        )
        require(
            design_id in design_map,
            "V08",
            f"Unknown assessment design: {design_id}",
        )

        for artifact_id in assessment["evidence_artifact_ids"]:
            require(
                artifact_id in design_map[design_id],
                "V08",
                f"Unresolved evidence: {design_id}/{artifact_id}",
            )


def main():
    check_files()

    # V02: Parse JSON and check schema definitions.
    documents = {}
    for folder in ("registry", "schemas", "examples"):
        for path in sorted((ROOT / folder).rglob("*.json")):
            relative_path = path.relative_to(ROOT).as_posix()
            documents[relative_path] = load_json(relative_path)

            if folder == "schemas" and path.name.endswith(".schema.json"):
                check_schema(documents[relative_path], relative_path)

    print("[PASS] V02 JSON syntax and schema definitions")

    competency_validator = Draft202012Validator(
        documents["schemas/competency.schema.json"]
    )
    portfolio_validator = Draft202012Validator(
        documents["schemas/portfolio.schema.json"]
    )

    # V04: Verify canonical registries before resolving references.
    competency_registry = documents["registry/competencies.json"]
    competency_ids = check_registry(
        competency_registry, "competencies", COMPETENCY_IDS
    )
    check_registry(
        documents["registry/principles.json"],
        "principles",
        PRINCIPLE_IDS,
    )
    level_ids = check_registry(
        documents["registry/maturity-levels.json"],
        "maturity_levels",
        LEVEL_IDS,
    )

    print("[PASS] V04 Registry identifiers")

    # V03: Validate each competency and all three initial fixtures.
    for entry in competency_registry["competencies"]:
        validate_schema(entry, competency_validator, entry["id"])

    fixtures = (*POSITIVE_EXAMPLES, NEGATIVE_EXAMPLE)

    for path in fixtures:
        validate_schema(documents[path], portfolio_validator, path)

    print("[PASS] V03 Competencies and fixtures are schema-valid")

    expected_types = {
        POSITIVE_EXAMPLES[0]: "structural_design",
        POSITIVE_EXAMPLES[1]: "architect_portfolio",
        NEGATIVE_EXAMPLE: "architect_portfolio",
    }
    for path, expected_type in expected_types.items():
        require(
            documents[path]["record_type"] == expected_type,
            "V09",
            f"{path}: expected {expected_type}",
        )

    # V05-V08: Validate positive fixtures.
    portfolio_ids = set()

    for path in fixtures:
        record = documents[path]
        if record["record_type"] == "architect_portfolio":
            portfolio_id = record["portfolio_id"]
            require(
                portfolio_id not in portfolio_ids,
                "V06",
                f"Duplicate portfolio_id: {portfolio_id}",
            )
            portfolio_ids.add(portfolio_id)

    for path in POSITIVE_EXAMPLES:
        validate_record(documents[path], competency_ids, level_ids)
        print(f"[PASS] V05-V08 {path}")

    # V09-V10: Reject the negative fixture for its intended reason.
    # A schema rejection above is a failure, not an expected result.
    try:
        validate_record(
            documents[NEGATIVE_EXAMPLE], competency_ids, level_ids
        )
    except CheckError as exc:
        require(
            exc.rule == "V08"
            and exc.message == "Unresolved evidence: DES-001/ART-999",
            "V10",
            f"Unexpected rejection: {exc}",
        )
        print(f"[EXPECTED REJECTION] {NEGATIVE_EXAMPLE}: {exc}")
    else:
        raise CheckError("V09", "Invalid portfolio was accepted")

    # Remove only the intended bad reference from a temporary copy.
    # The repaired fixture must satisfy every other applicable check.
    repaired = deepcopy(documents[NEGATIVE_EXAMPLE])
    for assessment in repaired["assessments"]:
        if assessment["design_id"] == "DES-001":
            ids = assessment["evidence_artifact_ids"]
            if "ART-999" in ids:
                ids.remove("ART-999")
    try:
        validate_schema(repaired, portfolio_validator, "Repaired fixture")
        validate_record(repaired, competency_ids, level_ids)
    except CheckError as exc:
        raise CheckError("V10", f"Additional fixture defect: {exc}") from exc

    print("[PASS] V09 Positive and negative fixtures")
    print("[PASS] V10 Expected negative rule and evidence reference")
    print()
    print("AISA v0.1.0 validation passed.")
    print("Scope: repository and record consistency only.")
    print("No professional certification or operational safety is established.")


if __name__ == "__main__":
    try:
        main()
    except CheckError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)

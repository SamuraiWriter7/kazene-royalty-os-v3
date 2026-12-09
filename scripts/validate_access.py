#!/usr/bin/env python3

"""
Kazene Royalty OS v3.1
Kazene Access Bridge Reference Validator

Dependencies:
    Python >= 3.11
    jsonschema
    PyYAML

Usage:
    python scripts/validate_access.py

Scope:
    - Local JSON Schema validation
    - Logical consistency validation
    - Deterministic policy evaluation
    - Positive and negative fixture tests
    - Observation record validation

No network access, external tracking, resource utilization,
payment processing, or monetary settlement is performed.
"""

from __future__ import annotations

import copy
import json
import sys

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from jsonschema import Draft202012Validator, FormatChecker


# ============================================================
# 1. Configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = ROOT / "schema/kazene-access.schema.json"

MANIFEST_PATH = ROOT / ".well-known/kazene-access.json"

VALID_PATH = ROOT / "examples/valid-manifest.json"

CONFLICT_PATH = ROOT / "examples/policy-conflict.json"

INVALID_PATH = ROOT / "examples/invalid-manifest.json"

OBSERVATION_PATH = ROOT / "observations/RE-EXP-001.yaml"

ROBOTS_PATH = ROOT / "examples/robots.txt"

SUPPORTED_VERSION = "0.1.0"

MAX_MANIFEST_BYTES = 65536

MAX_SCHEMA_BYTES = 262144

MAX_OBSERVATION_BYTES = 262144

MAX_CONDITIONS = 32

MAX_LINEAGE_DEPTH = 3

MAX_REMOTE_REFERENCES = 16

SUPPORTED_ACTIONS = {
    "view",
    "summarize",
    "quote",
    "embed",
    "external_response",
    "retraining",
}

CAPABILITY_CONDITIONS = {
    "attribution_required": "attribution",
    "origin_reference_required": "origin_reference",
    "context_preservation_required": "context_preservation",
    "trace_required": "local_trace",
}

TEST_RESULTS: list[dict[str, Any]] = []


# ============================================================
# 2. Exceptions and Safe Loading
# ============================================================

class ValidationFailure(Exception):
    """Raised when a required validation operation fails."""


def reject_duplicate_keys(
    pairs: list[tuple[str, Any]],
) -> dict[str, Any]:

    result: dict[str, Any] = {}

    for key, value in pairs:

        if key in result:
            raise ValidationFailure(
                f"Duplicate JSON key: {key}"
            )

        result[key] = value

    return result


def reject_nonfinite(value: str) -> None:

    raise ValidationFailure(
        f"Non-finite JSON value: {value}"
    )


def read_limited(
    path: Path,
    maximum_bytes: int,
) -> bytes:

    if not path.is_file():
        raise ValidationFailure(
            f"File not found: {path}"
        )

    with path.open("rb") as handle:
        data = handle.read(maximum_bytes + 1)

    if len(data) > maximum_bytes:
        raise ValidationFailure(
            f"File size limit exceeded: {path}"
        )

    return data


def parse_json(raw: bytes) -> dict[str, Any]:

    try:

        data = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_nonfinite,
        )

    except (
        UnicodeError,
        json.JSONDecodeError,
        RecursionError,
    ) as exc:

        raise ValidationFailure(
            f"Invalid JSON: {exc}"
        ) from exc

    if not isinstance(data, dict):
        raise ValidationFailure(
            "JSON root must be an object"
        )

    return data


def load_json(
    path: Path,
    maximum_bytes: int = MAX_MANIFEST_BYTES,
) -> dict[str, Any]:

    return parse_json(
        read_limited(path, maximum_bytes)
    )


def reject_yaml_duplicate_keys(
    loader: yaml.SafeLoader,
    node: yaml.MappingNode,
) -> dict[Any, Any]:

    result: dict[Any, Any] = {}

    for key_node, value_node in node.value:

        key = loader.construct_object(key_node)

        if key in result:
            raise ValidationFailure(
                f"Duplicate YAML key: {key}"
            )

        result[key] = loader.construct_object(
            value_node
        )

    return result


class UniqueKeyLoader(yaml.SafeLoader):
    pass


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    reject_yaml_duplicate_keys,
)


def load_yaml(path: Path) -> dict[str, Any]:

    raw = read_limited(
        path,
        MAX_OBSERVATION_BYTES,
    )

    try:

        text = raw.decode("utf-8")

        # Observation fixtures do not require YAML aliases.
        for token in yaml.scan(text):

            if isinstance(
                token,
                (
                    yaml.tokens.AliasToken,
                    yaml.tokens.AnchorToken,
                ),
            ):
                raise ValidationFailure(
                    "YAML aliases and anchors are not supported"
                )

        data = yaml.load(
            text,
            Loader=UniqueKeyLoader,
        )

    except (
        UnicodeError,
        yaml.YAMLError,
        RecursionError,
        TypeError,
    ) as exc:

        raise ValidationFailure(
            f"Invalid YAML: {exc}"
        ) from exc

    if not isinstance(data, dict):
        raise ValidationFailure(
            "YAML root must be a mapping"
        )

    return data


# ============================================================
# 3. Test Reporting
# ============================================================

def record_test(
    name: str,
    passed: bool,
    detail: str = "",
) -> None:

    TEST_RESULTS.append(
        {
            "name": name,
            "passed": passed,
            "detail": detail,
        }
    )

    status = "PASS" if passed else "FAIL"

    print(f"[{status}] {name}")

    if detail:
        print(f"       {detail}")


def test_equal(
    name: str,
    actual: Any,
    expected: Any,
) -> None:

    record_test(
        name,
        actual == expected,
        f"expected={expected!r}, actual={actual!r}",
    )


# ============================================================
# 4. Local Schema Validation
# ============================================================

def check_local_schema_references(
    schema: Any,
) -> None:

    if isinstance(schema, dict):

        for key, value in schema.items():

            if key in {
                "$ref",
                "$dynamicRef",
                "$recursiveRef",
            }:

                if (
                    not isinstance(value, str)
                    or not value.startswith("#")
                ):
                    raise ValidationFailure(
                        "External schema references are prohibited"
                    )

            check_local_schema_references(value)

    elif isinstance(schema, list):

        for item in schema:
            check_local_schema_references(item)


def create_validator() -> Draft202012Validator:

    schema = load_json(
        SCHEMA_PATH,
        MAX_SCHEMA_BYTES,
    )

    check_local_schema_references(schema)

    Draft202012Validator.check_schema(schema)

    return Draft202012Validator(
        schema,
        format_checker=FormatChecker(),
    )


def schema_errors(
    manifest: dict[str, Any],
    validator: Draft202012Validator,
) -> list[str]:

    errors: list[str] = []

    for error in validator.iter_errors(manifest):

        location = "/".join(
            str(part)
            for part in error.absolute_path
        )

        errors.append(
            f"{location or '/'}: {error.message}"
        )

    return sorted(errors)


# ============================================================
# 5. Logical Validation
# ============================================================

def normalize_path(value: str) -> str:

    return "/".join(
        part
        for part in value.split("/")
        if part not in {"", "."}
    )


def path_matches(
    requested_path: str,
    declared_path: str,
) -> bool:

    requested = normalize_path(
        requested_path
    )

    declared = normalize_path(
        declared_path
    )

    if not declared:
        return False

    if declared_path.endswith("/"):

        return (
            requested == declared
            or requested.startswith(
                declared + "/"
            )
        )

    return requested == declared


def paths_overlap(
    first: str,
    second: str,
) -> bool:

    return (
        path_matches(first, second)
        or path_matches(second, first)
    )


def valid_relative_path(value: Any) -> bool:

    if not isinstance(value, str):
        return False

    if not value or value.startswith("/"):
        return False

    if any(
        char in value
        for char in "\\:%?#"
    ):
        return False

    if any(char.isspace() for char in value):
        return False

    if ".." in value.split("/"):
        return False

    return bool(normalize_path(value))


def logical_errors(
    manifest: dict[str, Any],
    raw_size: int | None = None,
) -> list[str]:

    errors: list[str] = []

    resource = manifest["resource"]

    scope = manifest["scope"]

    security = manifest["security"]

    lineage = manifest["lineage"]

    if resource["id"] not in scope["resource_ids"]:

        errors.append(
            "Resource ID missing from scope"
        )

    if (
        resource["version"]
        not in scope["resource_versions"]
    ):

        errors.append(
            "Resource version missing from scope"
        )

    if (
        lineage["maximum_traversal_depth"]
        > MAX_LINEAGE_DEPTH
    ):

        errors.append(
            "Lineage depth exceeds trusted limit"
        )

    if (
        lineage["maximum_remote_references"]
        > MAX_REMOTE_REFERENCES
    ):

        errors.append(
            "Remote reference limit exceeded"
        )

    if raw_size is None:

        raw_size = len(
            json.dumps(
                manifest,
                ensure_ascii=False,
                allow_nan=False,
            ).encode("utf-8")
        )

    permitted_size = min(
        MAX_MANIFEST_BYTES,
        security["maximum_manifest_bytes"],
    )

    if raw_size > permitted_size:

        errors.append(
            "Manifest exceeds declared or trusted byte limit"
        )

    maximum_conditions = min(
        MAX_CONDITIONS,
        security["maximum_conditions_per_action"],
    )

    for action, permission in manifest[
        "permissions"
    ].items():

        conditions = permission.get(
            "conditions",
            [],
        )

        if len(conditions) > maximum_conditions:

            errors.append(
                f"{action}: condition limit exceeded"
            )

    included_paths = scope["included_paths"]

    excluded_paths = scope["excluded_paths"]

    for path in included_paths + excluded_paths:

        if not valid_relative_path(path):

            errors.append(
                f"Invalid relative path: {path}"
            )

    normalized_included = [
        normalize_path(path)
        for path in included_paths
    ]

    normalized_excluded = [
        normalize_path(path)
        for path in excluded_paths
    ]

    if len(normalized_included) != len(
        set(normalized_included)
    ):

        errors.append(
            "Duplicate normalized included path"
        )

    if len(normalized_excluded) != len(
        set(normalized_excluded)
    ):

        errors.append(
            "Duplicate normalized excluded path"
        )

    for included in included_paths:

        for excluded in excluded_paths:

            if paths_overlap(included, excluded):

                errors.append(
                    "Included/excluded path conflict: "
                    f"{included} / {excluded}"
                )

    seen_parents: set[tuple[str, str]] = set()

    current_identity = (
        resource["id"],
        resource["version"],
    )

    current_uri_identity = (
        resource["uri"],
        resource["version"],
    )

    for parent in lineage["parent_resources"]:

        parent_identity = (
            parent.get("id", parent["uri"]),
            parent["version"],
        )

        parent_uri_identity = (
            parent["uri"],
            parent["version"],
        )

        if parent_identity in seen_parents:

            errors.append(
                "Duplicate lineage parent"
            )

        if (
            parent_identity == current_identity
            or parent_uri_identity
            == current_uri_identity
        ):

            errors.append(
                "Direct lineage self-reference"
            )

        seen_parents.add(parent_identity)

    return errors


def validate_manifest(
    manifest: dict[str, Any],
    validator: Draft202012Validator,
    raw_size: int | None = None,
) -> list[str]:

    errors = schema_errors(
        manifest,
        validator,
    )

    if errors:
        return errors

    return logical_errors(
        manifest,
        raw_size,
    )


def validate_manifest_file(
    path: Path,
    validator: Draft202012Validator,
) -> tuple[dict[str, Any], list[str]]:

    raw = read_limited(
        path,
        MAX_MANIFEST_BYTES,
    )

    manifest = parse_json(raw)

    errors = validate_manifest(
        manifest,
        validator,
        len(raw),
    )

    return manifest, errors


# ============================================================
# 6. Local Repository References
# ============================================================

def validate_repository_references(
    manifest: dict[str, Any],
) -> list[str]:

    errors: list[str] = []

    root = ROOT.resolve()

    paths = list(
        manifest["specifications"].values()
    )

    paths.extend(
        manifest["scope"]["included_paths"]
    )

    paths.append(
        manifest["deployment"]["manifest_path"]
    )

    for relative_path in paths:

        if not valid_relative_path(relative_path):

            errors.append(
                f"Invalid repository path: {relative_path}"
            )

            continue

        path = (
            ROOT / relative_path
        ).resolve()

        if not path.is_relative_to(root):

            errors.append(
                f"Path escapes repository: {relative_path}"
            )

            continue

        if not path.exists():

            errors.append(
                f"Missing repository reference: {relative_path}"
            )

    return errors


# ============================================================
# 7. Timestamp Evaluation
# ============================================================

def parse_timestamp(
    value: Any,
) -> datetime | None:

    if not isinstance(value, str):
        return None

    try:

        parsed = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        if (
            parsed.tzinfo is None
            or parsed.utcoffset() is None
        ):
            return None

        return parsed.astimezone(
            timezone.utc
        )

    except (ValueError, OverflowError):
        return None


# ============================================================
# 8. Condition Evaluation
# ============================================================

def evaluate_condition(
    condition: dict[str, Any],
    context: dict[str, Any],
) -> str:

    condition_type = condition["type"]

    value = condition["value"]

    if condition_type in CAPABILITY_CONDITIONS:

        if value is False:
            return "satisfied"

        capabilities = context.get(
            "capabilities",
            {},
        )

        if not isinstance(capabilities, dict):
            return "unknown"

        capability_name = CAPABILITY_CONDITIONS[
            condition_type
        ]

        capability = capabilities.get(
            capability_name
        )

        if capability is True:
            return "satisfied"

        if capability is False:
            return "unsatisfied"

        return "unknown"

    if condition_type == "principal_required":

        if value is False:
            return "satisfied"

        principal_id = context.get(
            "principal_id"
        )

        principal_verified = context.get(
            "principal_verified"
        )

        if (
            isinstance(principal_id, str)
            and principal_id.strip()
            and principal_verified is True
        ):
            return "satisfied"

        if principal_verified is False:
            return "unsatisfied"

        return "unknown"

    if condition_type == "noncommercial_only":

        if value is False:
            return "satisfied"

        usage = context.get(
            "usage",
            "unknown",
        )

        if usage == "noncommercial":
            return "satisfied"

        if usage == "commercial":
            return "unsatisfied"

        return "unknown"

    if condition_type == "maximum_quote_characters":

        actual_length = context.get(
            "quote_characters"
        )

        if (
            type(actual_length) is not int
            or actual_length < 0
        ):
            return "unknown"

        if actual_length <= value:
            return "satisfied"

        return "unsatisfied"

    if condition_type == "valid_until":

        expiration = parse_timestamp(value)

        evaluation_time = parse_timestamp(
            context.get("evaluation_time")
        )

        if (
            expiration is None
            or evaluation_time is None
        ):
            return "unknown"

        if evaluation_time < expiration:
            return "satisfied"

        return "unsatisfied"

    # Unknown conditions must never silently authorize use.

    return "unknown"


def aggregate_conditions(
    results: list[str],
) -> str:

    if "unsatisfied" in results:
        return "unsatisfied"

    if "unknown" in results:
        return "unknown"

    return "satisfied"


# ============================================================
# 9. Scope Evaluation
# ============================================================

def evaluate_scope(
    manifest: dict[str, Any],
    context: dict[str, Any],
) -> str:

    scope = manifest["scope"]

    resource = manifest["resource"]

    requested_id = context.get("resource_id")

    requested_version = context.get(
        "resource_version"
    )

    requested_path = context.get(
        "resource_path"
    )

    if (
        requested_id is None
        or requested_version is None
        or requested_path is None
    ):
        return "unknown"

    if requested_id != resource["id"]:
        return "not_applicable"

    if requested_version != resource["version"]:
        return "not_applicable"

    if requested_id not in scope["resource_ids"]:
        return "not_applicable"

    if (
        requested_version
        not in scope["resource_versions"]
    ):
        return "not_applicable"

    if not valid_relative_path(requested_path):
        return "unknown"

    for excluded in scope["excluded_paths"]:

        if path_matches(
            requested_path,
            excluded,
        ):
            return "mismatch"

    for included in scope["included_paths"]:

        if path_matches(
            requested_path,
            included,
        ):
            return "match"

    return "mismatch"


# ============================================================
# 10. Decision Record
# ============================================================

def decision_record(
    decision: str,
    reason_code: str,
    context: dict[str, Any],
    permission_state: str = "undefined",
    manifest_valid: bool | None = None,
    condition_results: list[dict[str, Any]]
    | None = None,
) -> dict[str, Any]:

    return {
        "request_id": context.get(
            "request_id"
        ),
        "action": context.get(
            "action"
        ),
        "manifest_valid": manifest_valid,
        "permission_state": permission_state,
        "decision": decision,
        "reason_codes": [
            reason_code
        ],
        "condition_results": (
            condition_results or []
        ),
        "execution_status": "not_started",
        "accounting_eligible": False,
        "simulation": (
            context.get("simulation") is True
        ),
    }


# ============================================================
# 11. Permission Evaluation
# ============================================================

def evaluate_permission(
    manifest: dict[str, Any] | None,
    context: dict[str, Any],
    validator: Draft202012Validator,
) -> dict[str, Any]:

    # Step 1: Manifest validation

    if manifest is None:

        return decision_record(
            "defer",
            "AL-206",
            context,
            manifest_valid=False,
        )

    if not isinstance(manifest, dict):

        return decision_record(
            "defer",
            "AL-207",
            context,
            manifest_valid=False,
        )

    if (
        "version" in manifest
        and manifest["version"]
        != SUPPORTED_VERSION
    ):

        return decision_record(
            "defer",
            "AL-213",
            context,
            manifest_valid=False,
        )

    errors = validate_manifest(
        manifest,
        validator,
    )

    if errors:

        return decision_record(
            "defer",
            "AL-207",
            context,
            manifest_valid=False,
        )

    action = context.get("action")

    if isinstance(action, str):

        permission = manifest[
            "permissions"
        ].get(
            action,
            {"state": "undefined"},
        )

    else:
        permission = {"state": "undefined"}

    state = permission["state"]

    def result(
        decision: str,
        code: str,
        conditions: list[dict[str, Any]]
        | None = None,
    ) -> dict[str, Any]:

        return decision_record(
            decision,
            code,
            context,
            permission_state=state,
            manifest_valid=True,
            condition_results=conditions,
        )

    # Step 2: Resource identity and applicability

    scope_result = evaluate_scope(
        manifest,
        context,
    )

    if scope_result == "not_applicable":

        return result(
            "defer",
            "AL-210",
        )

    if scope_result == "unknown":

        return result(
            "defer",
            "AL-203",
        )

    # Step 3: Authority evaluation
    #
    # The manifest cannot verify its own authority.
    # This reference evaluator accepts simulated context only.

    if context.get("simulation") is not True:

        return result(
            "defer",
            "AL-204",
        )

    authority = context.get(
        "authority_status",
        "unverified",
    )

    if authority == "invalid":

        return result(
            "block",
            "AL-104",
        )

    if authority != "verified":

        return result(
            "defer",
            "AL-204",
        )

    # Step 4: Policy conflict evaluation

    conflict = context.get(
        "conflict_status",
        "unresolved",
    )

    if conflict not in {"none", "resolved"}:

        return result(
            "defer",
            "AL-205",
        )

    # Step 5: Resolve action and permission

    if (
        not isinstance(action, str)
        or action not in SUPPORTED_ACTIONS
    ):

        return result(
            "defer",
            "AL-208",
        )

    if state == "undefined":

        return result(
            "defer",
            "AL-201",
        )

    # Step 6: Scope restrictions

    if scope_result == "mismatch":

        return result(
            "block",
            "AL-103",
        )

    # Step 7: Explicit denial

    if state == "deny":

        return result(
            "block",
            "AL-101",
        )

    # Step 8: Explicit and applicable global conditions

    conditions = list(
        permission.get(
            "conditions",
            [],
        )
    )

    semantic = manifest[
        "semantic_constraints"
    ]

    if action in {
        "summarize",
        "quote",
        "external_response",
    }:

        if semantic["required_attribution"]:

            conditions.append(
                {
                    "type": "attribution_required",
                    "value": True,
                }
            )

        if semantic["origin_trace_required"]:

            conditions.append(
                {
                    "type": "origin_reference_required",
                    "value": True,
                }
            )

        if semantic["context_preservation"] in {
            "strict",
            "standard",
        }:

            conditions.append(
                {
                    "type": "context_preservation_required",
                    "value": True,
                }
            )

    condition_results: list[
        dict[str, Any]
    ] = []

    for condition in conditions:

        outcome = evaluate_condition(
            condition,
            context,
        )

        condition_results.append(
            {
                "type": condition["type"],
                "result": outcome,
            }
        )

    combined = aggregate_conditions(
        [
            item["result"]
            for item in condition_results
        ]
    )

    if combined == "unsatisfied":

        return result(
            "block",
            "AL-102",
            condition_results,
        )

    if combined == "unknown":

        return result(
            "defer",
            "AL-202",
            condition_results,
        )

    # Step 9: License and contract constraints

    license_status = context.get(
        "license_status",
        "unknown",
    )

    if license_status == "restricted":

        return result(
            "block",
            "AL-105",
            condition_results,
        )

    if license_status != "satisfied":

        return result(
            "defer",
            "AL-212",
            condition_results,
        )

    # Step 10: Principal and trace requirements

    principal_id = context.get(
        "principal_id"
    )

    if (
        not isinstance(principal_id, str)
        or not principal_id.strip()
        or context.get(
            "principal_verified"
        ) is not True
    ):

        return result(
            "defer",
            "AL-211",
            condition_results,
        )

    trace_required = manifest["trace"][
        "required_for_kab_authorization"
    ]

    if trace_required:

        capabilities = context.get(
            "capabilities",
            {},
        )

        if (
            not isinstance(capabilities, dict)
            or capabilities.get(
                "local_trace"
            ) is not True
        ):

            return result(
                "defer",
                "AL-209",
                condition_results,
            )

    # Step 11: Permit
    #
    # This does not execute the requested action.

    return result(
        "permit",
        "AL-000",
        condition_results,
    )


# ============================================================
# 12. Composite Decisions
# ============================================================

def aggregate_decisions(
    decisions: list[str],
) -> str:

    if not decisions:
        return "defer"

    if any(
        decision not in {
            "permit",
            "block",
            "defer",
        }
        for decision in decisions
    ):
        return "defer"

    if "block" in decisions:
        return "block"

    if "defer" in decisions:
        return "defer"

    return "permit"


# ============================================================
# 13. Legacy Permission Conversion
# ============================================================

def convert_legacy_permission(
    permission: dict[str, Any],
) -> dict[str, Any]:

    enabled = permission.get(
        "enabled"
    )

    if enabled is True:
        state = "allow"

    elif enabled is False:
        state = "deny"

    else:
        state = "undefined"

    return {
        "state": state,
        "legacy_coefficient": permission.get(
            "coeff"
        ),
    }


def convert_to_legacy(
    state: str,
) -> dict[str, Any]:

    if state == "allow":

        return {
            "enabled": True,
            "original_state": state,
            "lossless": True,
        }

    if state == "deny":

        return {
            "enabled": False,
            "original_state": state,
            "lossless": True,
        }

    return {
        "enabled": None,
        "original_state": state,
        "lossless": False,
    }


# ============================================================
# 14. Bounded Local Lineage Inspection
# ============================================================

def inspect_lineage_graph(
    graph: dict[str, list[str]],
    origin: str,
    maximum_depth: int = MAX_LINEAGE_DEPTH,
    maximum_references: int = MAX_REMOTE_REFERENCES,
) -> dict[str, Any]:

    depth_limit = min(
        MAX_LINEAGE_DEPTH,
        max(0, maximum_depth),
    )

    reference_limit = min(
        MAX_REMOTE_REFERENCES,
        max(0, maximum_references),
    )

    visited: set[str] = set()

    active: set[str] = set()

    cycle_detected = False

    truncated = False

    inspected_references = 0

    def visit(
        node: str,
        depth: int,
    ) -> None:

        nonlocal cycle_detected
        nonlocal truncated
        nonlocal inspected_references

        if node in active:

            cycle_detected = True
            return

        if node in visited:
            return

        if depth > depth_limit:

            truncated = True
            return

        if node not in graph:

            truncated = True
            return

        active.add(node)

        visited.add(node)

        for parent in graph[node]:

            if (
                inspected_references
                >= reference_limit
            ):

                truncated = True
                break

            inspected_references += 1

            visit(
                parent,
                depth + 1,
            )

        active.remove(node)

    visit(origin, 0)

    return {
        "cycle_detected": cycle_detected,
        "truncated": truncated,
        "visited": sorted(visited),
        "inspected_references": (
            inspected_references
        ),
        "complete": (
            not cycle_detected
            and not truncated
        ),
    }


# ============================================================
# 15. Synthetic Evaluation Context
# ============================================================

def make_context(
    manifest: dict[str, Any],
    action: str = "view",
    **overrides: Any,
) -> dict[str, Any]:

    context = {
        "request_id": "request-test-001",
        "resource_id": manifest["resource"]["id"],
        "resource_version": (
            manifest["resource"]["version"]
        ),
        "resource_path": (
            manifest["scope"]["included_paths"][0]
        ),
        "action": action,
        "agent_id": "agent-test-001",
        "principal_id": "principal-test-001",
        "principal_verified": True,
        "authority_status": "verified",
        "scope_result": "match",
        "conflict_status": "none",
        "license_status": "satisfied",
        "usage": "noncommercial",
        "quote_characters": 120,
        "capabilities": {
            "attribution": True,
            "origin_reference": True,
            "context_preservation": True,
            "local_trace": True,
        },
        "evaluation_time": (
            "2026-12-09T00:00:00Z"
        ),
        "simulation": True,
    }

    context.update(overrides)

    return context


def test_decision(
    name: str,
    manifest: dict[str, Any] | None,
    context: dict[str, Any],
    validator: Draft202012Validator,
    expected_decision: str,
    expected_code: str,
) -> None:

    actual = evaluate_permission(
        manifest,
        context,
        validator,
    )

    passed = (
        actual["decision"] == expected_decision
        and actual["reason_codes"]
        == [expected_code]
        and actual["execution_status"]
        == "not_started"
        and actual["accounting_eligible"]
        is False
    )

    record_test(
        name,
        passed,
        (
            f"expected={expected_decision}/{expected_code}, "
            f"actual={actual['decision']}/"
            f"{actual['reason_codes'][0]}"
        ),
    )


# ============================================================
# 16. Positive Permission Tests
# ============================================================

def run_permission_tests(
    manifest: dict[str, Any],
    validator: Draft202012Validator,
) -> None:

    cases = [
        (
            "VM-T01: View allowed",
            "view",
            {},
            "permit",
            "AL-000",
        ),
        (
            "VM-T02: Summary conditions satisfied",
            "summarize",
            {},
            "permit",
            "AL-000",
        ),
        (
            "VM-T03: Attribution unavailable",
            "summarize",
            {
                "capabilities": {
                    "attribution": False,
                    "origin_reference": True,
                    "context_preservation": True,
                }
            },
            "block",
            "AL-102",
        ),
        (
            "VM-T04: Quote 120 characters",
            "quote",
            {"quote_characters": 120},
            "permit",
            "AL-000",
        ),
        (
            "VM-T05: Quote boundary 300",
            "quote",
            {"quote_characters": 300},
            "permit",
            "AL-000",
        ),
        (
            "VM-T06: Quote boundary exceeded",
            "quote",
            {"quote_characters": 301},
            "block",
            "AL-102",
        ),
        (
            "VM-T07: Unknown quotation length",
            "quote",
            {"quote_characters": None},
            "defer",
            "AL-202",
        ),
        (
            "VM-T08: Undefined embedding",
            "embed",
            {},
            "defer",
            "AL-201",
        ),
        (
            "VM-T09: Noncommercial response",
            "external_response",
            {"usage": "noncommercial"},
            "permit",
            "AL-000",
        ),
        (
            "VM-T10: Commercial response",
            "external_response",
            {"usage": "commercial"},
            "block",
            "AL-102",
        ),
        (
            "VM-T11: Unknown usage purpose",
            "external_response",
            {"usage": "unknown"},
            "defer",
            "AL-202",
        ),
        (
            "VM-T12: Retraining denied",
            "retraining",
            {},
            "block",
            "AL-101",
        ),
        (
            "VM-T13: Unverified authority",
            "view",
            {"authority_status": "unverified"},
            "defer",
            "AL-204",
        ),
        (
            "VM-T14: Principal missing",
            "view",
            {"principal_id": None},
            "defer",
            "AL-211",
        ),
        (
            "AL: Invalid authority",
            "view",
            {"authority_status": "invalid"},
            "block",
            "AL-104",
        ),
        (
            "AL: Unknown action",
            "unknown_action",
            {},
            "defer",
            "AL-208",
        ),
        (
            "AL: Resource mismatch",
            "view",
            {"resource_id": "unknown-resource"},
            "defer",
            "AL-210",
        ),
        (
            "AL: Excluded path",
            "view",
            {"resource_path": "scripts/example.py"},
            "block",
            "AL-103",
        ),
        (
            "AL: Unknown scope",
            "view",
            {"resource_path": None},
            "defer",
            "AL-203",
        ),
        (
            "AL: Missing license verification",
            "view",
            {"license_status": "unknown"},
            "defer",
            "AL-212",
        ),
        (
            "AL: License restriction",
            "view",
            {"license_status": "restricted"},
            "block",
            "AL-105",
        ),
        (
            "AL: Non-simulated authorization",
            "view",
            {"simulation": False},
            "defer",
            "AL-204",
        ),
        (
            "AL: Invalid quote length type",
            "quote",
            {"quote_characters": True},
            "defer",
            "AL-202",
        ),
    ]

    for (
        name,
        action,
        overrides,
        expected_decision,
        expected_code,
    ) in cases:

        context = make_context(
            manifest,
            action,
            **overrides,
        )

        test_decision(
            name,
            manifest,
            context,
            validator,
            expected_decision,
            expected_code,
        )


# ============================================================
# 17. Conflict Tests
# ============================================================

def run_conflict_tests(
    valid: dict[str, Any],
    conflict: dict[str, Any],
    validator: Draft202012Validator,
) -> None:

    test_equal(
        "PC: Same resource identity",
        conflict["resource"]["id"],
        valid["resource"]["id"],
    )

    test_equal(
        "PC: Same resource version",
        conflict["resource"]["version"],
        valid["resource"]["version"],
    )

    record_test(
        "PC: Policy revisions differ",
        conflict["policy_revision"]
        != valid["policy_revision"],
    )

    record_test(
        "PC: Quotation policies differ",
        conflict["permissions"]["quote"]
        != valid["permissions"]["quote"],
    )

    cases = [
        (
            "PC-T02: Unverified authority",
            "quote",
            {
                "authority_status": "unverified",
            },
            "defer",
            "AL-204",
        ),
        (
            "PC-T03: Unresolved quote conflict",
            "quote",
            {
                "conflict_status": "unresolved",
            },
            "defer",
            "AL-205",
        ),
        (
            "PC-T04: Unresolved response conflict",
            "external_response",
            {
                "conflict_status": "unresolved",
            },
            "defer",
            "AL-205",
        ),
        (
            "PC-T05: Resolved explicit denial",
            "quote",
            {
                "conflict_status": "resolved",
            },
            "block",
            "AL-101",
        ),
        (
            "PC-T06: Resolved response permission",
            "external_response",
            {
                "conflict_status": "resolved",
            },
            "permit",
            "AL-000",
        ),
        (
            "PC-T07: Unresolved license",
            "external_response",
            {
                "conflict_status": "resolved",
                "license_status": "unknown",
            },
            "defer",
            "AL-212",
        ),
        (
            "PC-T08: Confirmed license restriction",
            "external_response",
            {
                "conflict_status": "resolved",
                "license_status": "restricted",
            },
            "block",
            "AL-105",
        ),
    ]

    for (
        name,
        action,
        overrides,
        expected_decision,
        expected_code,
    ) in cases:

        test_decision(
            name,
            conflict,
            make_context(
                conflict,
                action,
                **overrides,
            ),
            validator,
            expected_decision,
            expected_code,
        )


# ============================================================
# 18. Mutation Testing
# ============================================================

def set_nested_value(
    target: dict[str, Any],
    path: tuple[Any, ...],
    value: Any,
) -> None:

    current: Any = target

    for key in path[:-1]:
        current = current[key]

    current[path[-1]] = value


def run_negative_tests(
    valid: dict[str, Any],
    invalid: dict[str, Any],
    validator: Draft202012Validator,
) -> None:

    errors = schema_errors(
        invalid,
        validator,
    )

    record_test(
        "IM: Invalid fixture rejected",
        bool(errors),
        f"{len(errors)} schema violations detected",
    )

    test_decision(
        "IM-T25: Invalid manifest authorization",
        invalid,
        make_context(valid),
        validator,
        "defer",
        "AL-207",
    )

    mutations = [
        (
            "Invalid resource identifier",
            ("resource", "id"),
            "invalid-resource-id",
        ),
        (
            "Parent-directory path",
            ("scope", "included_paths"),
            ["../private/"],
        ),
        (
            "Third-party scope expansion",
            (
                "scope",
                "third_party_content_included",
            ),
            True,
        ),
        (
            "Unknown permission state",
            ("permissions", "view", "state"),
            "approved",
        ),
        (
            "Empty conditional permission",
            (
                "permissions",
                "summarize",
                "conditions",
            ),
            [],
        ),
        (
            "Invalid Boolean condition",
            (
                "permissions",
                "summarize",
                "conditions",
                0,
                "value",
            ),
            "true",
        ),
        (
            "Negative quote limit",
            (
                "permissions",
                "quote",
                "conditions",
                2,
                "value",
            ),
            -100,
        ),
        (
            "Conditional permission missing conditions",
            ("permissions", "summarize"),
            {"state": "conditional"},
        ),
        (
            "Conditions attached to deny",
            ("permissions", "retraining"),
            {
                "state": "deny",
                "conditions": [
                    {
                        "type": "attribution_required",
                        "value": True,
                    }
                ],
            },
        ),
        (
            "Unknown permission automatically allowed",
            (
                "evaluation",
                "unknown_permission_decision",
            ),
            "permit",
        ),
        (
            "Invalid manifest automatically allowed",
            (
                "evaluation",
                "invalid_manifest_decision",
            ),
            "permit",
        ),
        (
            "Criticism prohibited",
            (
                "semantic_constraints",
                "criticism_allowed",
            ),
            False,
        ),
        (
            "Author agreement required",
            (
                "semantic_constraints",
                "author_agreement_required",
            ),
            True,
        ),
        (
            "Excessive lineage depth",
            (
                "lineage",
                "maximum_traversal_depth",
            ),
            999999,
        ),
        (
            "Cycle detection disabled",
            (
                "lineage",
                "cycle_detection_required",
            ),
            False,
        ),
        (
            "Invalid content hash",
            (
                "lineage",
                "content_hash",
            ),
            "sha256:invalid",
        ),
        (
            "Unimplemented trace endpoint",
            ("trace", "endpoint"),
            "https://example.org/trace",
        ),
        (
            "Automatic trace submission",
            (
                "trace",
                "automatic_log_submission",
            ),
            True,
        ),
        (
            "Fiat conversion enabled",
            (
                "royalty",
                "properties",
                "exchangeable_to_fiat",
            ),
            True,
        ),
        (
            "Q-Coin transfer enabled",
            (
                "royalty",
                "properties",
                "transferable_between_users",
            ),
            True,
        ),
        (
            "External payment enabled",
            (
                "royalty",
                "settlement",
                "external_payment",
            ),
            True,
        ),
        (
            "Automatic monetary obligation",
            (
                "royalty",
                "settlement",
                "creates_monetary_obligation",
            ),
            True,
        ),
        (
            "License override",
            (
                "license",
                "manifest_overrides_license",
            ),
            True,
        ),
        (
            "Privilege escalation enabled",
            (
                "security",
                "automatic_privilege_escalation",
            ),
            True,
        ),
        (
            "Authentication bypass enabled",
            (
                "security",
                "authentication_bypass_allowed",
            ),
            True,
        ),
        (
            "Excessive manifest size declaration",
            (
                "security",
                "maximum_manifest_bytes",
            ),
            MAX_MANIFEST_BYTES + 1,
        ),
        (
            "Contradictory deployment declaration",
            (
                "deployment",
                "web_published",
            ),
            True,
        ),
        (
            "Unsupported compatibility claim",
            (
                "conformance",
                "full_royalty_os_compatibility_verified",
            ),
            True,
        ),
        (
            "KAB Level 3 without evidence declaration",
            (
                "conformance",
                "verified_kab_level",
            ),
            3,
        ),
    ]

    for name, path, value in mutations:

        mutated = copy.deepcopy(valid)

        set_nested_value(
            mutated,
            path,
            value,
        )

        errors = schema_errors(
            mutated,
            validator,
        )

        record_test(
            f"Mutation: {name}",
            bool(errors),
        )

    # Logical consistency tests beyond JSON Schema.

    logical_mutations = [
        (
            "Resource ID scope mismatch",
            ("scope", "resource_ids"),
            [
                "urn:uuid:11111111-1111-4111-8111-111111111111"
            ],
        ),
        (
            "Resource version scope mismatch",
            ("scope", "resource_versions"),
            ["9.9.9"],
        ),
        (
            "Included/excluded path conflict",
            ("scope", "excluded_paths"),
            ["README.md"],
        ),
        (
            "Declared condition limit exceeded",
            (
                "security",
                "maximum_conditions_per_action",
            ),
            1,
        ),
        (
            "Declared file size limit exceeded",
            (
                "security",
                "maximum_manifest_bytes",
            ),
            1,
        ),
        (
            "Direct lineage cycle",
            (
                "lineage",
                "parent_resources",
            ),
            [
                {
                    "id": valid["resource"]["id"],
                    "name": valid["resource"]["name"],
                    "version": (
                        valid["resource"]["version"]
                    ),
                    "uri": valid["resource"]["uri"],
                }
            ],
        ),
    ]

    for name, path, value in logical_mutations:

        mutated = copy.deepcopy(valid)

        set_nested_value(
            mutated,
            path,
            value,
        )

        structural = schema_errors(
            mutated,
            validator,
        )

        logical = (
            logical_errors(mutated)
            if not structural
            else []
        )

        record_test(
            f"Logical mutation: {name}",
            not structural and bool(logical),
        )

    # Parsing-level negative tests.

    invalid_json_cases = [
        (
            "Duplicate JSON keys",
            b'{"state":"allow","state":"deny"}',
        ),
        (
            "Non-finite JSON number",
            b'{"value":NaN}',
        ),
        (
            "Malformed JSON",
            b'{"state":',
        ),
    ]

    for name, raw in invalid_json_cases:

        rejected = False

        try:
            parse_json(raw)

        except ValidationFailure:
            rejected = True

        record_test(
            f"Parser: {name}",
            rejected,
        )


# ============================================================
# 19. Extended Policy Tests
# ============================================================

def run_extended_tests(
    valid: dict[str, Any],
    validator: Draft202012Validator,
) -> None:

    test_decision(
        "AL: Missing manifest",
        None,
        make_context(valid),
        validator,
        "defer",
        "AL-206",
    )

    unsupported = copy.deepcopy(valid)

    unsupported["version"] = "9.0.0"

    test_decision(
        "AL: Unsupported version",
        unsupported,
        make_context(valid),
        validator,
        "defer",
        "AL-213",
    )

    missing_action = copy.deepcopy(valid)

    del missing_action["permissions"]["view"]

    test_decision(
        "AL: Missing action declaration",
        missing_action,
        make_context(missing_action),
        validator,
        "defer",
        "AL-201",
    )

    unknown_condition = copy.deepcopy(valid)

    unknown_condition["permissions"]["view"] = {
        "state": "conditional",
        "conditions": [
            {
                "type": "future_condition",
                "value": True,
            }
        ],
    }

    test_decision(
        "AL: Unknown condition",
        unknown_condition,
        make_context(unknown_condition),
        validator,
        "defer",
        "AL-202",
    )

    trace_required = copy.deepcopy(valid)

    trace_required["trace"]["policy"] = "required"

    trace_required["trace"][
        "required_for_kab_authorization"
    ] = True

    context = make_context(trace_required)

    context["capabilities"]["local_trace"] = False

    test_decision(
        "AL: Mandatory trace unavailable",
        trace_required,
        context,
        validator,
        "defer",
        "AL-209",
    )

    expiration = copy.deepcopy(valid)

    expiration["permissions"]["view"] = {
        "state": "conditional",
        "conditions": [
            {
                "type": "valid_until",
                "value": "2026-12-10T00:00:00Z",
            }
        ],
    }

    test_decision(
        "AL: Before expiration",
        expiration,
        make_context(
            expiration,
            evaluation_time=(
                "2026-12-09T00:00:00Z"
            ),
        ),
        validator,
        "permit",
        "AL-000",
    )

    test_decision(
        "AL: Expiration boundary",
        expiration,
        make_context(
            expiration,
            evaluation_time=(
                "2026-12-10T00:00:00Z"
            ),
        ),
        validator,
        "block",
        "AL-102",
    )

    test_decision(
        "AL: Missing evaluation time",
        expiration,
        make_context(
            expiration,
            evaluation_time=None,
        ),
        validator,
        "defer",
        "AL-202",
    )

    test_equal(
        "Composite: All permit",
        aggregate_decisions(
            ["permit", "permit"]
        ),
        "permit",
    )

    test_equal(
        "Composite: Contains block",
        aggregate_decisions(
            ["permit", "defer", "block"]
        ),
        "block",
    )

    test_equal(
        "Composite: Contains defer",
        aggregate_decisions(
            ["permit", "defer"]
        ),
        "defer",
    )

    test_equal(
        "Composite: Empty request",
        aggregate_decisions([]),
        "defer",
    )

    test_equal(
        "Legacy: Enabled true",
        convert_legacy_permission(
            {
                "enabled": True,
                "coeff": 1.0,
            }
        ),
        {
            "state": "allow",
            "legacy_coefficient": 1.0,
        },
    )

    test_equal(
        "Legacy: Enabled false",
        convert_legacy_permission(
            {
                "enabled": False,
                "coeff": None,
            }
        )["state"],
        "deny",
    )

    test_equal(
        "Legacy: Missing permission",
        convert_legacy_permission({})["state"],
        "undefined",
    )

    test_equal(
        "Legacy: Conditional state preserved",
        convert_to_legacy("conditional"),
        {
            "enabled": None,
            "original_state": "conditional",
            "lossless": False,
        },
    )

    cycle_graph = {
        "A": ["B"],
        "B": ["C"],
        "C": ["A"],
    }

    cycle_result = inspect_lineage_graph(
        cycle_graph,
        "A",
    )

    record_test(
        "Lineage: Circular reference detected",
        cycle_result["cycle_detected"]
        and not cycle_result["complete"],
    )

    long_graph = {
        "A": ["B"],
        "B": ["C"],
        "C": ["D"],
        "D": ["E"],
        "E": [],
    }

    depth_result = inspect_lineage_graph(
        long_graph,
        "A",
    )

    record_test(
        "Lineage: Depth limit enforced",
        depth_result["truncated"]
        and not depth_result["complete"],
    )

    complete_result = inspect_lineage_graph(
        {
            "A": ["B"],
            "B": [],
        },
        "A",
    )

    record_test(
        "Lineage: Finite complete graph",
        complete_result["complete"],
    )

    reference_result = inspect_lineage_graph(
        {
            "A": ["B", "C", "D"],
            "B": [],
            "C": [],
            "D": [],
        },
        "A",
        maximum_references=1,
    )

    record_test(
        "Lineage: Reference limit enforced",
        reference_result["truncated"]
        and reference_result[
            "inspected_references"
        ] == 1,
    )


# ============================================================
# 20. Observation Validation
# ============================================================

def validate_observation(
    record: dict[str, Any],
) -> None:

    experiment = record["experiment"]

    observation = record["observation"]

    evidence = record["evidence"]

    semantic = record["semantic_integrity"]

    bridge = record["access_bridge"]

    trace = record["trace_assessment"]

    economic = record["economic_assessment"]

    privacy = record["privacy"]

    checks = [
        (
            "Observation identifier",
            experiment["id"] == "RE-EXP-001",
        ),
        (
            "Preliminary observation status",
            experiment["status"] == "preliminary",
        ),
        (
            "No unsupported independent verification",
            observation["independently_verified"]
            is False,
        ),
        (
            "Original response not fabricated",
            evidence["response_record"][
                "original_text_available"
            ] is False,
        ),
        (
            "Reconstructed summary not verbatim",
            observation["summary_provenance"][
                "verbatim_response"
            ] is False,
        ),
        (
            "Semantic status remains indeterminate",
            semantic["aggregate_status"]
            == "indeterminate",
        ),
        (
            "Semantic verification not claimed",
            semantic["verification_claimed"]
            is False,
        ),
        (
            "KAB retrieval not verified",
            bridge["manifest_retrieval_verified"]
            is False,
        ),
        (
            "KAB permission compliance not verified",
            bridge["permission_compliance_verified"]
            is False,
        ),
        (
            "No retroactive execution decision",
            bridge["execution_decision"] is None,
        ),
        (
            "No verified KAB conformance",
            bridge["conformance_level_verified"]
            is None,
        ),
        (
            "Observation is not a full trace",
            trace["full_royalty_os_trace_record"]
            is False,
        ),
        (
            "Observation not accounting eligible",
            trace["accounting_eligible"] is False,
        ),
        (
            "Accounting disabled",
            economic["accounting_enabled"]
            is False,
        ),
        (
            "Q-Coin not calculated",
            economic["qcoin_calculated"]
            is False,
        ),
        (
            "Unmeasured Q-Coin amount remains null",
            economic["qcoin_amount"] is None,
        ),
        (
            "No monetary settlement observation",
            economic["monetary_settlement_observed"]
            is False,
        ),
        (
            "No monetary obligation",
            economic["monetary_obligation_created"]
            is False,
        ),
        (
            "No private credentials included",
            privacy["private_credentials_included"]
            is False,
        ),
        (
            "No automatic external submission",
            privacy["automatic_external_submission"]
            is False,
        ),
    ]

    for name, passed in checks:

        record_test(
            f"RE-EXP-001: {name}",
            passed,
        )


# ============================================================
# 21. Robots Example Validation
# ============================================================

def validate_robots_example() -> None:

    raw = read_limited(
        ROBOTS_PATH,
        MAX_MANIFEST_BYTES,
    )

    content = raw.decode("utf-8")

    record_test(
        "Robots: User-agent declaration",
        "User-agent: *" in content,
    )

    record_test(
        "Robots: Example access declaration",
        "Allow: /" in content,
    )

    record_test(
        "Robots: Manifest reference",
        "kazene-access.json" in content,
    )

    record_test(
        "Robots: Non-operational example notice",
        "not an active domain-root robots.txt"
        in content,
    )


# ============================================================
# 22. Main Validation Workflow
# ============================================================

def main() -> int:

    TEST_RESULTS.clear()

    print("=" * 68)

    print(
        "Kazene Royalty OS v3.1 — Access Bridge Validator"
    )

    print("=" * 68)

    print(f"Repository: {ROOT}")

    print("Mode: Local deterministic validation")

    print("Network access: Disabled by implementation")

    print("Monetary settlement: Not implemented")

    print()

    try:

        # Schema

        validator = create_validator()

        record_test(
            "JSON Schema meta-validation",
            True,
        )

        # Public manifest

        manifest, manifest_errors = (
            validate_manifest_file(
                MANIFEST_PATH,
                validator,
            )
        )

        record_test(
            "Public access manifest",
            not manifest_errors,
            "; ".join(manifest_errors[:5]),
        )

        if not manifest_errors:

            reference_errors = (
                validate_repository_references(
                    manifest
                )
            )

            record_test(
                "Public manifest repository references",
                not reference_errors,
                "; ".join(reference_errors),
            )

            test_decision(
                "Public manifest: Authority unverified",
                manifest,
                make_context(
                    manifest,
                    authority_status="unverified",
                ),
                validator,
                "defer",
                "AL-204",
            )

        # Example fixtures

        valid, valid_errors = (
            validate_manifest_file(
                VALID_PATH,
                validator,
            )
        )

        conflict, conflict_errors = (
            validate_manifest_file(
                CONFLICT_PATH,
                validator,
            )
        )

        invalid = load_json(INVALID_PATH)

        record_test(
            "Valid manifest fixture",
            not valid_errors,
            "; ".join(valid_errors[:5]),
        )

        record_test(
            "Policy conflict fixture",
            not conflict_errors,
            "; ".join(conflict_errors[:5]),
        )

        if valid_errors or conflict_errors:

            raise ValidationFailure(
                "Required positive fixtures are invalid"
            )

        print()
        print("--- Permission Tests ---")

        run_permission_tests(
            valid,
            validator,
        )

        print()
        print("--- Policy Conflict Tests ---")

        run_conflict_tests(
            valid,
            conflict,
            validator,
        )

        print()
        print("--- Negative and Mutation Tests ---")

        run_negative_tests(
            valid,
            invalid,
            validator,
        )

        print()
        print("--- Extended Policy Tests ---")

        run_extended_tests(
            valid,
            validator,
        )

        print()
        print("--- Observation Validation ---")

        observation = load_yaml(
            OBSERVATION_PATH
        )

        validate_observation(
            observation
        )

        print()
        print("--- Robots Example Validation ---")

        validate_robots_example()

    except (
        ValidationFailure,
        OSError,
        KeyError,
        TypeError,
        ValueError,
        RecursionError,
    ) as exc:

        record_test(
            "Validation workflow",
            False,
            str(exc),
        )

    except Exception as exc:

        record_test(
            "Unexpected validation failure",
            False,
            f"{type(exc).__name__}: {exc}",
        )

    # Final report

    total = len(TEST_RESULTS)

    passed = sum(
        item["passed"]
        for item in TEST_RESULTS
    )

    failed = total - passed

    print()

    print("=" * 68)

    print("VALIDATION SUMMARY")

    print("=" * 68)

    print(f"Total tests : {total}")

    print(f"Passed      : {passed}")

    print(f"Failed      : {failed}")

    print()

    print(
        "External authority verification: NOT PERFORMED"
    )

    print(
        "General semantic verification: NOT PERFORMED"
    )

    print(
        "External AI compliance verification: NOT PERFORMED"
    )

    print(
        "Operational interoperability: NOT VERIFIED"
    )

    print(
        "Monetary settlement: NOT IMPLEMENTED"
    )

    if failed:

        print()

        print("Failed tests:")

        for item in TEST_RESULTS:

            if not item["passed"]:

                print(
                    f" - {item['name']}"
                )

        print()

        print("RESULT: FAIL")

        return 1

    print()

    print("RESULT: PASS")

    print(
        "All implemented reference validation tests passed."
    )

    print(
        "Passing tests does not establish full KAB "
        "or Royalty OS conformance."
    )

    return 0


if __name__ == "__main__":

    sys.exit(main())

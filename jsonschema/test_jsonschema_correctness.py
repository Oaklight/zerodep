"""Correctness tests for zerodep jsonschema module."""

import copy
import itertools
import os
import re
import sys
import warnings

import pytest

# Our jsonschema.py shadows the third-party 'jsonschema' package (pulled in
# by pydantic / other deps).  Evict it from sys.modules before importing ours.
_this_dir = os.path.dirname(__file__)
_cached_jsonschema = sys.modules.pop("jsonschema", None)
_cached_jsonschema_sub = {}
for _k in list(sys.modules):
    if _k.startswith("jsonschema."):
        _cached_jsonschema_sub[_k] = sys.modules.pop(_k)

sys.path.insert(0, _this_dir)

from jsonschema import (  # noqa: E402
    UNSUPPORTED_SCHEMA_KEYS,
    RefExpansionLimitError,
    SchemaValidationError,
    flatten_schema,
    iter_errors,
    merge_allof,
    resolve_refs,
    sanitize,
    schema_validate,
    simplify_unions,
)

# ---------------------------------------------------------------------------
# Phase 1 — resolve_refs
# ---------------------------------------------------------------------------


class TestResolveRefs:
    """$ref resolution tests."""

    def test_basic_defs(self):
        schema = {
            "type": "object",
            "properties": {"user": {"$ref": "#/$defs/User"}},
            "$defs": {
                "User": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                }
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["user"] == {
            "type": "object",
            "properties": {"name": {"type": "string"}},
        }
        assert "$defs" not in result

    def test_definitions_key(self):
        schema = {
            "type": "object",
            "properties": {"item": {"$ref": "#/definitions/Item"}},
            "definitions": {
                "Item": {"type": "string"},
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["item"] == {"type": "string"}
        assert "definitions" not in result

    def test_sibling_keys_preserved(self):
        schema = {
            "type": "object",
            "properties": {
                "user": {
                    "$ref": "#/$defs/User",
                    "description": "The user object",
                }
            },
            "$defs": {
                "User": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                }
            },
        }
        result = resolve_refs(schema)
        user = result["properties"]["user"]
        assert user["description"] == "The user object"
        assert user["type"] == "object"

    def test_sibling_overrides_def(self):
        """Sibling keys should take priority over definition keys."""
        schema = {
            "type": "object",
            "properties": {
                "user": {
                    "$ref": "#/$defs/User",
                    "description": "overridden",
                }
            },
            "$defs": {
                "User": {
                    "type": "object",
                    "description": "from def",
                    "properties": {"name": {"type": "string"}},
                }
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["user"]["description"] == "overridden"

    def test_chained_refs(self):
        """A → B → C chain should resolve fully."""
        schema = {
            "type": "object",
            "properties": {"a": {"$ref": "#/$defs/A"}},
            "$defs": {
                "A": {"$ref": "#/$defs/B"},
                "B": {"type": "integer"},
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["a"] == {"type": "integer"}

    def test_unresolvable_ref_dropped(self):
        schema = {
            "type": "object",
            "properties": {
                "x": {"$ref": "#/$defs/Missing", "description": "kept"},
            },
            "$defs": {},
        }
        with pytest.warns(UserWarning, match="Unresolvable"):
            result = resolve_refs(schema)
        assert "$ref" not in result["properties"]["x"]
        assert result["properties"]["x"]["description"] == "kept"

    @pytest.mark.parametrize(
        ("ref", "redacted"),
        [
            (
                "https://user:secret@example.com/schema.json",
                "https://example.com/schema.json",
            ),
            (
                "//user:secret@example.com/schema.json",
                "//example.com/schema.json",
            ),
            (
                "user:secret@example.com/schema.json",
                "example.com/schema.json",
            ),
        ],
    )
    def test_unresolvable_ref_warning_redacts_userinfo(self, ref, redacted):
        """A dropped $ref must not leak credentials into the warning."""
        schema = {"type": "object", "properties": {"x": {"$ref": ref}}}

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            resolve_refs(schema)

        messages = [str(item.message) for item in caught]
        assert len(messages) == 1
        assert "secret" not in messages[0]
        assert redacted in messages[0]

    def test_ref_warning_leaves_a_plain_url_unchanged(self):
        """A URL without userinfo is quoted exactly as it appeared."""
        schema = {
            "type": "object",
            "properties": {"x": {"$ref": "https://example.com/schema.json"}},
        }

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            resolve_refs(schema)

        assert "'https://example.com/schema.json'" in str(caught[0].message)

    def test_ref_warning_does_not_redact_an_email_address(self):
        """A bare email address has no colon and must survive."""
        schema = {"type": "object", "properties": {"x": {"$ref": "user@example.com"}}}

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            resolve_refs(schema)

        assert "user@example.com" in str(caught[0].message)

    def test_nested_ref_in_items(self):
        schema = {
            "type": "array",
            "items": {"$ref": "#/$defs/Item"},
            "$defs": {"Item": {"type": "string"}},
        }
        result = resolve_refs(schema)
        assert result["items"] == {"type": "string"}

    def test_ref_in_allof(self):
        schema = {
            "allOf": [
                {"$ref": "#/$defs/Base"},
                {"properties": {"extra": {"type": "boolean"}}},
            ],
            "$defs": {
                "Base": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                }
            },
        }
        result = resolve_refs(schema)
        # $ref inside allOf[0] should be resolved.
        assert result["allOf"][0] == {
            "type": "object",
            "properties": {"name": {"type": "string"}},
        }

    def test_input_not_mutated(self):
        schema = {
            "properties": {"x": {"$ref": "#/$defs/X"}},
            "$defs": {"X": {"type": "string"}},
        }
        original = copy.deepcopy(schema)
        resolve_refs(schema)
        assert schema == original

    def test_generic_json_pointer(self):
        """OpenAPI-style #/components/schemas/XXX reference."""
        schema = {
            "type": "object",
            "properties": {
                "error": {"$ref": "#/components/schemas/Error"},
            },
            "components": {
                "schemas": {
                    "Error": {
                        "type": "object",
                        "properties": {
                            "code": {"type": "integer"},
                            "message": {"type": "string"},
                        },
                    }
                }
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["error"] == {
            "type": "object",
            "properties": {
                "code": {"type": "integer"},
                "message": {"type": "string"},
            },
        }
        # components should NOT be stripped (only $defs/definitions are)
        assert "components" in result

    def test_deeply_nested_pointer(self):
        """Multi-segment JSON Pointer resolution."""
        schema = {
            "type": "object",
            "properties": {
                "item": {"$ref": "#/a/b/c/Item"},
            },
            "a": {"b": {"c": {"Item": {"type": "string"}}}},
        }
        result = resolve_refs(schema)
        assert result["properties"]["item"] == {"type": "string"}

    def test_rfc6901_escapes(self):
        """RFC 6901: ~0 → ~, ~1 → /."""
        schema = {
            "type": "object",
            "properties": {
                "x": {"$ref": "#/$defs/a~1b"},
            },
            "$defs": {
                "a/b": {"type": "integer"},
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["x"] == {"type": "integer"}

    def test_circular_ref_protection(self):
        """Circular $ref should not cause infinite recursion."""
        schema = {
            "type": "object",
            "properties": {
                "node": {"$ref": "#/$defs/Node"},
            },
            "$defs": {
                "Node": {
                    "type": "object",
                    "properties": {
                        "child": {"$ref": "#/$defs/Node"},
                    },
                }
            },
        }
        result = resolve_refs(schema)
        # First level resolved
        node = result["properties"]["node"]
        assert node["type"] == "object"
        # Second level: circular ref dropped, child has no $ref
        child = node["properties"]["child"]
        assert "$ref" not in child

    def test_openapi_style_spec(self):
        """Full OpenAPI-like spec with components/schemas references."""
        schema = {
            "openapi": "3.0.0",
            "paths": {
                "/users": {
                    "get": {
                        "responses": {
                            "200": {
                                "content": {
                                    "application/json": {
                                        "schema": {
                                            "type": "array",
                                            "items": {
                                                "$ref": "#/components/schemas/User"
                                            },
                                        }
                                    }
                                }
                            },
                            "422": {
                                "content": {
                                    "application/json": {
                                        "schema": {"$ref": "#/components/schemas/Error"}
                                    }
                                }
                            },
                        }
                    }
                }
            },
            "components": {
                "schemas": {
                    "User": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            "name": {"type": "string"},
                        },
                    },
                    "Error": {
                        "type": "object",
                        "properties": {
                            "detail": {
                                "type": "array",
                                "items": {
                                    "$ref": "#/components/schemas/ValidationError"
                                },
                            }
                        },
                    },
                    "ValidationError": {
                        "type": "object",
                        "properties": {
                            "loc": {"type": "array", "items": {"type": "string"}},
                            "msg": {"type": "string"},
                        },
                    },
                }
            },
        }
        result = resolve_refs(schema)

        # User inlined in items
        items = result["paths"]["/users"]["get"]["responses"]["200"]["content"][
            "application/json"
        ]["schema"]["items"]
        assert items["type"] == "object"
        assert "id" in items["properties"]

        # Error inlined, with nested ValidationError also resolved
        error = result["paths"]["/users"]["get"]["responses"]["422"]["content"][
            "application/json"
        ]["schema"]
        assert error["type"] == "object"
        detail_items = error["properties"]["detail"]["items"]
        assert detail_items["type"] == "object"
        assert "msg" in detail_items["properties"]


class TestRefExpansionBudget:
    """A schema whose refs fan out is refused, not expanded without bound."""

    @staticmethod
    def _bomb(levels: int) -> dict:
        """Nest one definition per level, each referencing the next twice."""
        defs = {}
        for i in range(levels):
            target = (
                {"$ref": f"#/$defs/L{i + 1}"} if i + 1 < levels else {"type": "string"}
            )
            defs[f"L{i}"] = {
                "type": "object",
                "properties": {"a": dict(target), "b": dict(target)},
            }
        return {"$ref": "#/$defs/L0", "$defs": defs}

    def test_expansion_budget_is_enforced(self):
        with pytest.raises(RefExpansionLimitError) as excinfo:
            resolve_refs(
                self._bomb(8),
                max_ref_expansions=2,
                max_expanded_nodes=10**6,
            )
        assert excinfo.value.limit == "expansions"
        assert excinfo.value.reached > excinfo.value.maximum

    def test_node_budget_is_enforced(self):
        with pytest.raises(RefExpansionLimitError) as excinfo:
            resolve_refs(self._bomb(12), max_expanded_nodes=2_000)
        assert excinfo.value.limit == "nodes"
        assert excinfo.value.reached > 2_000

    def test_budget_error_is_a_value_error(self):
        with pytest.raises(ValueError):
            resolve_refs(self._bomb(8), max_expanded_nodes=100)

    def test_non_positive_budgets_are_rejected(self):
        with pytest.raises(ValueError, match="max_ref_expansions"):
            resolve_refs({}, max_ref_expansions=0)
        with pytest.raises(ValueError, match="max_expanded_nodes"):
            resolve_refs({}, max_expanded_nodes=-1)

    def test_a_larger_budget_resolves_the_schema(self):
        result = resolve_refs(
            self._bomb(4),
            max_ref_expansions=1_000,
            max_expanded_nodes=10_000,
        )
        assert "$defs" not in result
        assert result["properties"]["a"]["properties"]["a"]["type"] == "object"

    def test_repeated_refs_are_expanded_once_but_not_aliased(self):
        schema = {
            "type": "object",
            "properties": {
                "a": {"$ref": "#/$defs/Item"},
                "b": {"$ref": "#/$defs/Item"},
            },
            "$defs": {
                "Item": {
                    "type": "object",
                    "properties": {"v": {"type": "integer"}},
                }
            },
        }
        result = resolve_refs(schema)
        assert result["properties"]["a"] == result["properties"]["b"]
        assert result["properties"]["a"] is not result["properties"]["b"]

    def test_error_ref_is_redacted(self):
        """The error's ``ref`` follows the same userinfo redaction as warnings."""
        error = RefExpansionLimitError(
            "expansions", 2, 1, "https://user:secret@example.com/schema.json"
        )
        assert "secret" not in str(error)
        assert error.ref == "https://example.com/schema.json"

    def test_deep_chain_counts_memo_overhead(self):
        """A long chain is bounded even when its output is small.

        Each memo key retains the resolution stack, so a chain costs
        quadratic memory in its depth even though the inlined tree is tiny.
        The node budget must account for that overhead.
        """
        depth = 100
        defs = {}
        for i in range(depth):
            target = (
                {"$ref": f"#/$defs/L{i + 1}"} if i + 1 < depth else {"type": "string"}
            )
            defs[f"L{i}"] = target
        schema = {"$ref": "#/$defs/L0", "$defs": defs}

        with pytest.raises(RefExpansionLimitError) as excinfo:
            resolve_refs(schema, max_expanded_nodes=1_000)
        assert excinfo.value.limit == "nodes"

    def test_flatten_schema_passes_the_budget(self):
        with pytest.raises(RefExpansionLimitError):
            flatten_schema(self._bomb(8), max_expanded_nodes=100)


# ---------------------------------------------------------------------------
# Phase 2 — merge_allof
# ---------------------------------------------------------------------------


class TestMergeAllOf:
    """allOf merging tests."""

    def test_single_element_unwrap(self):
        schema = {
            "allOf": [{"type": "object", "properties": {"a": {"type": "string"}}}]
        }
        result = merge_allof(schema)
        assert "allOf" not in result
        assert result["type"] == "object"
        assert result["properties"]["a"] == {"type": "string"}

    def test_merge_properties(self):
        schema = {
            "allOf": [
                {"type": "object", "properties": {"a": {"type": "string"}}},
                {"type": "object", "properties": {"b": {"type": "integer"}}},
            ]
        }
        result = merge_allof(schema)
        assert result["properties"]["a"] == {"type": "string"}
        assert result["properties"]["b"] == {"type": "integer"}

    def test_deep_merge_nested_properties(self):
        """Properties appearing in multiple allOf sub-schemas should be deep-merged."""
        schema = {
            "allOf": [
                {
                    "type": "object",
                    "properties": {
                        "user": {
                            "type": "object",
                            "properties": {"name": {"type": "string"}},
                        }
                    },
                },
                {
                    "type": "object",
                    "properties": {
                        "user": {
                            "type": "object",
                            "properties": {"age": {"type": "integer"}},
                        }
                    },
                },
            ]
        }
        result = merge_allof(schema)
        user = result["properties"]["user"]
        assert "name" in user["properties"]
        assert "age" in user["properties"]

    def test_required_union(self):
        schema = {
            "allOf": [
                {"required": ["a", "b"]},
                {"required": ["b", "c"]},
            ]
        }
        result = merge_allof(schema)
        assert result["required"] == ["a", "b", "c"]

    def test_type_intersection(self):
        schema = {
            "allOf": [
                {"type": ["object", "null"]},
                {"type": ["object", "string"]},
            ]
        }
        result = merge_allof(schema)
        assert result["type"] == "object"

    def test_type_intersection_no_overlap(self):
        schema = {
            "allOf": [
                {"type": "string"},
                {"type": "integer"},
            ]
        }
        result = merge_allof(schema)
        # Fallback: keep base type.
        assert result["type"] == "string"

    def test_numeric_constraints_tighten(self):
        schema = {
            "allOf": [
                {"minimum": 0, "maximum": 100},
                {"minimum": 10, "maximum": 50},
            ]
        }
        result = merge_allof(schema)
        assert result["minimum"] == 10  # max of lower bounds
        assert result["maximum"] == 50  # min of upper bounds

    def test_exclusive_constraints(self):
        schema = {
            "allOf": [
                {"exclusiveMinimum": 0, "exclusiveMaximum": 100},
                {"exclusiveMinimum": 5, "exclusiveMaximum": 80},
            ]
        }
        result = merge_allof(schema)
        assert result["exclusiveMinimum"] == 5
        assert result["exclusiveMaximum"] == 80

    def test_length_constraints(self):
        schema = {
            "allOf": [
                {"minLength": 1, "maxLength": 100},
                {"minLength": 5, "maxLength": 50},
            ]
        }
        result = merge_allof(schema)
        assert result["minLength"] == 5
        assert result["maxLength"] == 50

    def test_enum_intersection(self):
        schema = {
            "allOf": [
                {"enum": ["a", "b", "c"]},
                {"enum": ["b", "c", "d"]},
            ]
        }
        result = merge_allof(schema)
        assert result["enum"] == ["b", "c"]

    def test_enum_intersection_empty_fallback(self):
        schema = {
            "allOf": [
                {"enum": ["a"]},
                {"enum": ["b"]},
            ]
        }
        result = merge_allof(schema)
        # Fallback to override when intersection is empty.
        assert result["enum"] == ["b"]

    def test_items_deep_merge(self):
        schema = {
            "allOf": [
                {"items": {"type": "object", "properties": {"x": {"type": "string"}}}},
                {"items": {"type": "object", "properties": {"y": {"type": "integer"}}}},
            ]
        }
        result = merge_allof(schema)
        assert "x" in result["items"]["properties"]
        assert "y" in result["items"]["properties"]

    def test_sibling_keys_kept(self):
        schema = {
            "description": "top-level desc",
            "allOf": [
                {"type": "object", "properties": {"a": {"type": "string"}}},
            ],
        }
        result = merge_allof(schema)
        assert result["description"] == "top-level desc"
        assert result["type"] == "object"

    def test_nested_allof(self):
        schema = {
            "type": "object",
            "properties": {
                "inner": {
                    "allOf": [
                        {"type": "object", "properties": {"x": {"type": "string"}}},
                        {"properties": {"y": {"type": "integer"}}},
                    ]
                }
            },
        }
        result = merge_allof(schema)
        inner = result["properties"]["inner"]
        assert "allOf" not in inner
        assert "x" in inner["properties"]
        assert "y" in inner["properties"]

    def test_input_not_mutated(self):
        schema = {"allOf": [{"type": "string"}, {"minLength": 1}]}
        original = copy.deepcopy(schema)
        merge_allof(schema)
        assert schema == original

    def test_additional_properties_merge(self):
        schema = {
            "allOf": [
                {"additionalProperties": {"type": "string", "minLength": 1}},
                {"additionalProperties": {"type": "string", "maxLength": 100}},
            ]
        }
        result = merge_allof(schema)
        ap = result["additionalProperties"]
        assert ap["type"] == "string"
        assert ap["minLength"] == 1
        assert ap["maxLength"] == 100


# ---------------------------------------------------------------------------
# Phase 3 — simplify_unions
# ---------------------------------------------------------------------------


class TestSimplifyUnions:
    """anyOf/oneOf simplification tests."""

    def test_nullable_anyof(self):
        schema = {
            "anyOf": [
                {"type": "string"},
                {"type": "null"},
            ]
        }
        result = simplify_unions(schema)
        assert result["type"] == "string"
        assert result["nullable"] is True
        assert "anyOf" not in result

    def test_nullable_oneof(self):
        schema = {
            "oneOf": [
                {"type": "integer"},
                {"type": "null"},
            ]
        }
        result = simplify_unions(schema)
        assert result["type"] == "integer"
        assert result["nullable"] is True

    def test_single_variant_no_null(self):
        schema = {"anyOf": [{"type": "string", "minLength": 1}]}
        result = simplify_unions(schema)
        assert result["type"] == "string"
        assert result["minLength"] == 1
        assert "nullable" not in result
        assert "anyOf" not in result

    def test_multi_variant_preserved(self):
        schema = {
            "anyOf": [
                {"type": "string"},
                {"type": "integer"},
            ]
        }
        result = simplify_unions(schema)
        assert result["anyOf"] == [{"type": "string"}, {"type": "integer"}]
        assert "nullable" not in result

    def test_multi_variant_with_null(self):
        schema = {
            "anyOf": [
                {"type": "string"},
                {"type": "integer"},
                {"type": "null"},
            ]
        }
        result = simplify_unions(schema)
        assert result["anyOf"] == [{"type": "string"}, {"type": "integer"}]
        assert result["nullable"] is True

    def test_multi_variant_number_and_array(self):
        schema = {
            "anyOf": [
                {"type": "number"},
                {"type": "array", "items": {"type": "number"}},
                {"type": "null"},
            ]
        }
        result = simplify_unions(schema)
        assert result["anyOf"] == [
            {"type": "number"},
            {"type": "array", "items": {"type": "number"}},
        ]
        assert result["nullable"] is True

    def test_multi_variant_no_null(self):
        schema = {
            "oneOf": [
                {"type": "string"},
                {"type": "number"},
                {"type": "boolean"},
            ]
        }
        result = simplify_unions(schema)
        assert result["oneOf"] == [
            {"type": "string"},
            {"type": "number"},
            {"type": "boolean"},
        ]
        assert "nullable" not in result

    def test_all_null_variants(self):
        schema = {"anyOf": [{"type": "null"}, {"type": "null"}]}
        result = simplify_unions(schema)
        assert result.get("nullable") is True
        assert "anyOf" not in result

    def test_sibling_keys_preserved(self):
        schema = {
            "description": "a nullable string",
            "anyOf": [
                {"type": "string"},
                {"type": "null"},
            ],
        }
        result = simplify_unions(schema)
        assert result["description"] == "a nullable string"
        assert result["type"] == "string"
        assert result["nullable"] is True

    def test_sibling_deep_merged(self):
        """Sibling keys should be deep-merged, not shallow-overwritten."""
        schema = {
            "title": "MyField",
            "anyOf": [
                {
                    "type": "object",
                    "properties": {"a": {"type": "string"}},
                },
                {"type": "null"},
            ],
        }
        result = simplify_unions(schema)
        assert result["title"] == "MyField"
        assert result["properties"]["a"] == {"type": "string"}
        assert result["nullable"] is True

    def test_nested_anyof(self):
        schema = {
            "type": "object",
            "properties": {
                "field": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                }
            },
        }
        result = simplify_unions(schema)
        field = result["properties"]["field"]
        assert field["type"] == "string"
        assert field["nullable"] is True

    def test_input_not_mutated(self):
        schema = {"anyOf": [{"type": "string"}, {"type": "null"}]}
        original = copy.deepcopy(schema)
        simplify_unions(schema)
        assert schema == original

    def test_nullable_object_with_properties(self):
        """Complex nullable object: ensure properties are fully preserved."""
        schema = {
            "anyOf": [
                {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "age": {"type": "integer"},
                    },
                    "required": ["name"],
                },
                {"type": "null"},
            ]
        }
        result = simplify_unions(schema)
        assert result["type"] == "object"
        assert result["nullable"] is True
        assert result["properties"]["name"] == {"type": "string"}
        assert result["properties"]["age"] == {"type": "integer"}
        assert result["required"] == ["name"]


# ---------------------------------------------------------------------------
# Phase 4 — sanitize
# ---------------------------------------------------------------------------


class TestSanitize:
    """Sanitization and required-pruning tests."""

    def test_strip_default_keys(self):
        schema = {
            "type": "object",
            "$schema": "http://json-schema.org/draft-07/schema#",
            "$comment": "test",
            "deprecated": True,
            "readOnly": True,
            "examples": [{}],
            "properties": {"a": {"type": "string"}},
        }
        result = sanitize(schema)
        for key in ("$schema", "$comment", "deprecated", "readOnly", "examples"):
            assert key not in result
        assert result["properties"]["a"] == {"type": "string"}

    def test_strip_nested(self):
        schema = {
            "type": "object",
            "properties": {
                "a": {
                    "type": "string",
                    "deprecated": True,
                    "examples": ["hello"],
                }
            },
        }
        result = sanitize(schema)
        assert "deprecated" not in result["properties"]["a"]
        assert "examples" not in result["properties"]["a"]

    def test_extra_strip_keys(self):
        schema = {
            "type": "object",
            "additionalProperties": False,
            "properties": {"a": {"type": "string"}},
        }
        result = sanitize(schema, strip_keys={"additionalProperties"})
        assert "additionalProperties" not in result

    def test_required_pruned(self):
        schema = {
            "type": "object",
            "properties": {"a": {"type": "string"}},
            "required": ["a", "b", "c"],
        }
        result = sanitize(schema)
        assert result["required"] == ["a"]

    def test_required_all_orphaned(self):
        schema = {
            "type": "object",
            "properties": {"a": {"type": "string"}},
            "required": ["x", "y"],
        }
        result = sanitize(schema)
        assert "required" not in result

    def test_required_pruned_nested(self):
        schema = {
            "type": "object",
            "properties": {
                "inner": {
                    "type": "object",
                    "properties": {"x": {"type": "string"}},
                    "required": ["x", "y"],
                }
            },
        }
        result = sanitize(schema)
        assert result["properties"]["inner"]["required"] == ["x"]

    def test_required_without_properties_untouched(self):
        """If there's no 'properties', required should not be pruned."""
        schema = {"required": ["a", "b"]}
        result = sanitize(schema)
        assert result["required"] == ["a", "b"]

    def test_strip_in_array_items(self):
        schema = {
            "type": "array",
            "items": {
                "type": "object",
                "$comment": "should be stripped",
                "properties": {"x": {"type": "string"}},
            },
        }
        result = sanitize(schema)
        assert "$comment" not in result["items"]

    def test_input_not_mutated(self):
        schema = {"type": "string", "$comment": "test"}
        original = copy.deepcopy(schema)
        sanitize(schema)
        assert schema == original


# ---------------------------------------------------------------------------
# Phase 5 — flatten_schema (integration)
# ---------------------------------------------------------------------------


class TestFlattenSchema:
    """Full pipeline integration tests."""

    def test_simple_passthrough(self):
        schema = {
            "type": "object",
            "properties": {"name": {"type": "string"}},
        }
        result = flatten_schema(schema)
        assert result == schema

    def test_ref_plus_allof(self):
        schema = {
            "allOf": [
                {"$ref": "#/$defs/Base"},
                {"properties": {"extra": {"type": "boolean"}}, "required": ["extra"]},
            ],
            "$defs": {
                "Base": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"],
                }
            },
        }
        result = flatten_schema(schema)
        assert "$defs" not in result
        assert "allOf" not in result
        assert result["type"] == "object"
        assert result["properties"]["name"] == {"type": "string"}
        assert result["properties"]["extra"] == {"type": "boolean"}
        assert set(result["required"]) == {"name", "extra"}

    def test_ref_plus_anyof_nullable(self):
        schema = {
            "type": "object",
            "properties": {
                "address": {
                    "anyOf": [
                        {"$ref": "#/$defs/Address"},
                        {"type": "null"},
                    ]
                }
            },
            "$defs": {
                "Address": {
                    "type": "object",
                    "properties": {
                        "street": {"type": "string"},
                        "city": {"type": "string"},
                    },
                }
            },
        }
        result = flatten_schema(schema)
        addr = result["properties"]["address"]
        assert addr["type"] == "object"
        assert addr["nullable"] is True
        assert "street" in addr["properties"]

    def test_full_pipeline(self):
        """Complex schema with $ref + allOf + anyOf + unsupported keys."""
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "properties": {
                "config": {
                    "allOf": [
                        {"$ref": "#/$defs/BaseConfig"},
                        {
                            "properties": {
                                "timeout": {"type": "integer", "minimum": 1},
                            },
                            "required": ["timeout"],
                        },
                    ]
                },
                "label": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"},
                    ],
                    "description": "Optional label",
                    "deprecated": True,
                },
            },
            "$defs": {
                "BaseConfig": {
                    "type": "object",
                    "properties": {
                        "host": {"type": "string", "$comment": "server host"},
                    },
                    "required": ["host"],
                }
            },
        }
        result = flatten_schema(schema)

        # $ref resolved, $defs removed
        assert "$defs" not in result
        assert "$schema" not in result

        # allOf merged
        config = result["properties"]["config"]
        assert "allOf" not in config
        assert config["type"] == "object"
        assert "host" in config["properties"]
        assert "timeout" in config["properties"]
        assert set(config["required"]) == {"host", "timeout"}
        assert "$comment" not in config["properties"]["host"]

        # anyOf simplified
        label = result["properties"]["label"]
        assert label["type"] == "string"
        assert label["nullable"] is True
        assert label["description"] == "Optional label"
        assert "deprecated" not in label

    def test_input_not_mutated(self):
        schema = {
            "allOf": [{"type": "string"}, {"minLength": 1}],
            "$defs": {"X": {"type": "integer"}},
        }
        original = copy.deepcopy(schema)
        flatten_schema(schema)
        assert schema == original

    def test_real_world_llm_tool_schema(self):
        """Schema resembling a real LLM tool definition."""
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "filters": {
                    "allOf": [
                        {"$ref": "#/$defs/BaseFilter"},
                        {
                            "properties": {
                                "date_range": {
                                    "anyOf": [
                                        {
                                            "type": "object",
                                            "properties": {
                                                "start": {"type": "string"},
                                                "end": {"type": "string"},
                                            },
                                        },
                                        {"type": "null"},
                                    ],
                                }
                            }
                        },
                    ],
                },
            },
            "required": ["query", "filters"],
            "$defs": {
                "BaseFilter": {
                    "type": "object",
                    "properties": {
                        "limit": {
                            "type": "integer",
                            "minimum": 1,
                            "maximum": 100,
                            "$comment": "max results",
                        },
                    },
                    "required": ["limit"],
                }
            },
        }
        result = flatten_schema(schema)

        assert "$defs" not in result
        assert "allOf" not in result
        filters = result["properties"]["filters"]
        assert filters["type"] == "object"
        assert "limit" in filters["properties"]
        assert "$comment" not in filters["properties"]["limit"]

        date_range = filters["properties"]["date_range"]
        assert date_range["type"] == "object"
        assert date_range["nullable"] is True
        assert "start" in date_range["properties"]


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------


class TestEdgeCases:
    """Edge case tests."""

    def test_empty_schema(self):
        assert flatten_schema({}) == {}

    def test_no_ops_needed(self):
        schema = {"type": "string", "minLength": 1}
        assert flatten_schema(schema) == schema

    def test_deeply_nested(self):
        schema = {
            "type": "object",
            "properties": {
                "level1": {
                    "type": "object",
                    "properties": {
                        "level2": {
                            "type": "array",
                            "items": {
                                "allOf": [
                                    {
                                        "type": "object",
                                        "properties": {"a": {"type": "string"}},
                                    },  # noqa: E501
                                    {"properties": {"b": {"type": "integer"}}},
                                ]
                            },
                        }
                    },
                }
            },
        }
        result = flatten_schema(schema)
        item = result["properties"]["level1"]["properties"]["level2"]["items"]
        assert "allOf" not in item
        assert "a" in item["properties"]
        assert "b" in item["properties"]

    def test_allof_empty_list(self):
        schema = {"allOf": [], "type": "object"}
        result = merge_allof(schema)
        assert result == {"type": "object"}

    def test_anyof_not_a_list(self):
        """Non-list anyOf should be left alone."""
        schema = {"anyOf": "invalid"}
        result = simplify_unions(schema)
        assert result == {"anyOf": "invalid"}

    def test_strip_keys_constant_completeness(self):
        """Verify UNSUPPORTED_SCHEMA_KEYS contains expected entries."""
        expected = {
            "$schema",
            "$id",
            "$comment",
            "$anchor",
            "$dynamicAnchor",
            "$dynamicRef",
            "contentEncoding",
            "contentMediaType",
            "contentSchema",
            "deprecated",
            "readOnly",
            "writeOnly",
            "examples",
            "propertyNames",
            "const",
        }
        assert UNSUPPORTED_SCHEMA_KEYS == expected


# ---------------------------------------------------------------------------
# Regression: position-aware walkers (issue #153)
# ---------------------------------------------------------------------------


class TestPropertyNameCollisions:
    """Parameter names that collide with schema keywords must survive."""

    def _tool_schema(self, **props):
        """Build a minimal tool-parameter schema."""
        return {
            "type": "object",
            "properties": props,
            "required": list(props),
        }

    # -- sanitize ----------------------------------------------------------

    def test_param_named_title_survives_sanitize(self):
        schema = self._tool_schema(
            title={"type": "string"},
            name={"type": "string"},
        )
        result = sanitize(schema, strip_keys={"title"})
        assert "title" in result["properties"]
        assert "title" in result["required"]

    def test_param_named_deprecated_survives_sanitize(self):
        schema = self._tool_schema(
            deprecated={"type": "boolean"},
            name={"type": "string"},
        )
        result = sanitize(schema)
        assert "deprecated" in result["properties"]

    def test_param_named_examples_survives_sanitize(self):
        schema = self._tool_schema(
            examples={"type": "array", "items": {"type": "string"}},
            query={"type": "string"},
        )
        result = sanitize(schema)
        assert "examples" in result["properties"]

    def test_param_named_nullable_survives_sanitize(self):
        schema = self._tool_schema(
            nullable={"type": "boolean"},
            value={"type": "integer"},
        )
        result = sanitize(schema, strip_keys={"nullable"})
        assert "nullable" in result["properties"]

    def test_param_named_const_survives_sanitize(self):
        schema = self._tool_schema(
            const={"type": "string"},
        )
        result = sanitize(schema)
        assert "const" in result["properties"]

    def test_pattern_property_key_survives_sanitize(self):
        schema = {
            "type": "object",
            "patternProperties": {
                "title": {"type": "string"},
                "^x-": {"type": "string"},
            },
        }
        result = sanitize(schema, strip_keys={"title"})
        assert "title" in result["patternProperties"]

    def test_dependent_schemas_key_survives_sanitize(self):
        schema = {
            "type": "object",
            "properties": {"mode": {"type": "string"}},
            "dependentSchemas": {
                "title": {
                    "properties": {"subtitle": {"type": "string"}},
                },
            },
        }
        result = sanitize(schema, strip_keys={"title"})
        assert "title" in result["dependentSchemas"]

    def test_schema_keyword_title_still_stripped(self):
        """title as a schema keyword (not a param name) should still be stripped."""
        schema = {
            "type": "object",
            "title": "MyModel",
            "properties": {
                "name": {"type": "string", "title": "Name Field"},
            },
        }
        result = sanitize(schema, strip_keys={"title"})
        assert "title" not in result
        assert "title" not in result["properties"]["name"]
        assert "name" in result["properties"]

    def test_nested_object_param_named_title_survives(self):
        schema = {
            "type": "object",
            "properties": {
                "config": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "size": {"type": "integer"},
                    },
                    "required": ["title"],
                },
            },
        }
        result = sanitize(schema, strip_keys={"title"})
        inner = result["properties"]["config"]["properties"]
        assert "title" in inner
        assert "title" in result["properties"]["config"]["required"]

    def test_required_preserved_when_param_name_collides(self):
        schema = self._tool_schema(
            data_path={"type": "string"},
            title={"type": "string"},
            width={"type": "integer"},
        )
        result = sanitize(schema, strip_keys={"title"})
        assert sorted(result["required"]) == ["data_path", "title", "width"]
        assert sorted(result["properties"]) == ["data_path", "title", "width"]

    # -- simplify_unions ---------------------------------------------------

    def test_param_named_anyOf_survives_simplify(self):
        """A parameter literally named 'anyOf' should not trigger simplification."""
        schema = {
            "type": "object",
            "properties": {
                "anyOf": {"type": "string", "description": "filter expression"},
                "name": {"type": "string"},
            },
        }
        result = simplify_unions(schema)
        assert "anyOf" in result["properties"]
        assert result["properties"]["anyOf"]["type"] == "string"

    # -- merge_allof -------------------------------------------------------

    def test_param_named_allOf_survives_merge(self):
        """A parameter literally named 'allOf' should not trigger merging."""
        schema = {
            "type": "object",
            "properties": {
                "allOf": {"type": "string", "description": "merge strategy"},
                "name": {"type": "string"},
            },
        }
        result = merge_allof(schema)
        assert "allOf" in result["properties"]
        assert result["properties"]["allOf"]["type"] == "string"

    # -- flatten_schema (full pipeline) ------------------------------------

    def test_flatten_preserves_title_param(self):
        """The exact scenario from toolregistry#265."""
        schema = {
            "type": "object",
            "properties": {
                "data_path": {"type": "string", "description": "input file"},
                "title": {"type": "string", "description": "figure title"},
                "width": {"type": "integer", "default": 800},
            },
            "required": ["data_path", "title"],
        }
        result = flatten_schema(schema, strip_keys={"title", "nullable"})
        assert sorted(result["properties"]) == ["data_path", "title", "width"]
        assert sorted(result["required"]) == ["data_path", "title"]

    def test_flatten_preserves_multiple_colliding_params(self):
        schema = {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "deprecated": {"type": "boolean", "default": False},
                "examples": {"type": "array", "items": {"type": "string"}},
                "name": {"type": "string"},
            },
            "required": ["title", "name"],
        }
        result = flatten_schema(schema, strip_keys={"title", "nullable"})
        props = result["properties"]
        assert "title" in props
        assert "deprecated" in props
        assert "examples" in props
        assert "name" in props

    def test_flatten_strips_schema_keywords_but_keeps_param_names(self):
        """Schema-level title stripped, param-level title kept."""
        schema = {
            "type": "object",
            "title": "PlotParams",
            "deprecated": True,
            "properties": {
                "title": {"type": "string", "title": "Title", "deprecated": True},
                "size": {"type": "integer", "examples": [100, 200]},
            },
            "required": ["title"],
        }
        result = flatten_schema(schema, strip_keys={"title", "nullable"})
        # Schema-level keywords stripped
        assert "title" not in result
        assert "deprecated" not in result
        # Param "title" survives
        assert "title" in result["properties"]
        assert result["required"] == ["title"]
        # Schema keywords inside param sub-schemas are stripped
        assert "title" not in result["properties"]["title"]
        assert "deprecated" not in result["properties"]["title"]
        assert "examples" not in result["properties"]["size"]

    def test_flatten_with_ref_and_colliding_param(self):
        """$ref resolution + sanitization should not eat param named 'title'."""
        schema = {
            "type": "object",
            "properties": {
                "title": {"$ref": "#/$defs/Title"},
                "count": {"type": "integer"},
            },
            "required": ["title"],
            "$defs": {
                "Title": {"type": "string", "minLength": 1},
            },
        }
        result = flatten_schema(schema, strip_keys={"title", "nullable"})
        assert "title" in result["properties"]
        assert result["properties"]["title"] == {"type": "string", "minLength": 1}
        assert "title" in result["required"]


# ---------------------------------------------------------------------------
# Phase 6 — Data validation
# ---------------------------------------------------------------------------


_TYPE_VALUES = [
    ("str", "hello"),
    ("empty_str", ""),
    ("int", 42),
    ("zero", 0),
    ("negative", -1),
    ("float", 3.14),
    ("integral_float", 42.0),
    ("true", True),
    ("false", False),
    ("none", None),
    ("list", [1, 2]),
    ("object", {"a": 1}),
]

# (name, schema type value, independent acceptance model)
_TYPE_SCHEMAS = [
    ("string", "string", lambda value: type(value) is str),
    ("integer", "integer", lambda value: type(value) is int),
    ("number", "number", lambda value: type(value) is int or type(value) is float),
    ("boolean", "boolean", lambda value: type(value) is bool),
    ("null", "null", lambda value: value is None),
    ("array", "array", lambda value: type(value) is list),
    ("object", "object", lambda value: type(value) is dict),
    (
        "string|null",
        ["string", "null"],
        lambda value: type(value) is str or value is None,
    ),
    (
        "string|integer",
        ["string", "integer"],
        lambda value: type(value) is str or type(value) is int,
    ),
]


class TestSchemaValidateType:
    """Type keyword validation over an exhaustive values × types matrix."""

    def test_type_acceptance_matrix(self):
        failures = []
        for schema_name, type_val, accepts in _TYPE_SCHEMAS:
            schema = {"type": type_val}
            for value_name, value in _TYPE_VALUES:
                errors = iter_errors(value, schema)
                if accepts(value):
                    if errors:
                        failures.append((schema_name, value_name, "rejected"))
                elif len(errors) != 1 or errors[0].validator != "type":
                    failures.append((schema_name, value_name, "bad rejection", errors))
        assert not failures, f"type matrix failures: {failures!r}"

    def test_empty_schema_accepts_everything(self):
        failures = [
            value_name
            for value_name, value in _TYPE_VALUES
            if iter_errors(value, {}) != []
        ]
        assert not failures, f"empty schema rejected: {failures!r}"


_ENUM_VALUES = [
    ("int", 1),
    ("bool", True),
    ("zero", 0),
    ("false", False),
    ("numeric_str", "1"),
    ("str", "a"),
    ("none", None),
    ("list", [1]),
    ("object", {"a": 1}),
    ("float", 1.0),
]

_ENUM_SCHEMAS = [
    ("ints", [1, 2, 3]),
    ("bools", [True, False]),
    ("mixed", [1, "one", True]),
    ("with_null", ["a", "b", None]),
    ("float", [1.0]),
]

_CONST_SCHEMAS = [42, None, True, "x", 1.0]


def _type_aware_equal(value: object, candidate: object) -> bool:
    """JSON Schema equality as implemented: same Python type, then ``==``."""
    return type(value) is type(candidate) and value == candidate


class TestSchemaValidateEnum:
    """Enum keyword validation over the type-aware equality matrix."""

    def test_enum_acceptance_matrix(self):
        failures = []
        for schema_name, allowed in _ENUM_SCHEMAS:
            schema = {"enum": allowed}
            for value_name, value in _ENUM_VALUES:
                errors = iter_errors(value, schema)
                expected = any(_type_aware_equal(value, item) for item in allowed)
                if expected and errors:
                    failures.append((schema_name, value_name, "rejected"))
                elif not expected and (
                    len(errors) != 1 or errors[0].validator != "enum"
                ):
                    failures.append((schema_name, value_name, "bad rejection", errors))
        assert not failures, f"enum matrix failures: {failures!r}"


class TestSchemaValidateConst:
    """Const keyword validation over the type-aware equality matrix."""

    def test_const_acceptance_matrix(self):
        failures = []
        for const in _CONST_SCHEMAS:
            schema = {"const": const}
            for value_name, value in _ENUM_VALUES:
                errors = iter_errors(value, schema)
                expected = _type_aware_equal(value, const)
                if expected and errors:
                    failures.append((const, value_name, "rejected"))
                elif not expected and (
                    len(errors) != 1 or errors[0].validator != "const"
                ):
                    failures.append((const, value_name, "bad rejection", errors))
        assert not failures, f"const matrix failures: {failures!r}"


_STRING_VALUES = ["", *("x" * length for length in range(1, 8)), "abc", "ABC", "abc123"]

# (name, schema, allowed validators, independent acceptance model)
_STRING_SCHEMAS = [
    ("minLength", {"minLength": 3}, "minLength", lambda value: len(value) >= 3),
    ("maxLength", {"maxLength": 5}, "maxLength", lambda value: len(value) <= 5),
    (
        "bounded",
        {"minLength": 2, "maxLength": 5},
        {"minLength", "maxLength"},
        lambda value: 2 <= len(value) <= 5,
    ),
    (
        "pattern",
        {"pattern": "^[a-z]+$"},
        "pattern",
        lambda value: re.search("^[a-z]+$", value) is not None,
    ),
]


class TestSchemaValidateString:
    """String constraint keywords over length and pattern boundaries."""

    def test_string_constraint_matrix(self):
        failures = []
        for schema_name, schema, allowed, accepts in _STRING_SCHEMAS:
            allowed_set = {allowed} if isinstance(allowed, str) else set(allowed)
            for value in _STRING_VALUES:
                errors = iter_errors(value, schema)
                if accepts(value):
                    if errors:
                        failures.append((schema_name, value, "rejected"))
                else:
                    got = {error.validator for error in errors}
                    if not got or not got <= allowed_set:
                        failures.append((schema_name, value, "bad rejection", got))
        assert not failures, f"string matrix failures: {failures!r}"

    def test_string_constraints_skip_non_string(self):
        schema = {"minLength": 1, "maxLength": 10, "pattern": ".*"}
        for value in (42, None, [], {}, True):
            assert iter_errors(value, schema) == []


_NUMBER_VALUES = [*range(-2, 13), 0.5, 2.5, 7.5, 3.14, 10.0, -0.5]

_NUMBER_SCHEMAS = [
    ("minimum", {"minimum": 0}, "minimum", lambda value: value >= 0),
    ("maximum", {"maximum": 10}, "maximum", lambda value: value <= 10),
    (
        "exclusiveMinimum",
        {"exclusiveMinimum": 5},
        "exclusiveMinimum",
        lambda value: value > 5,
    ),
    (
        "exclusiveMaximum",
        {"exclusiveMaximum": 5},
        "exclusiveMaximum",
        lambda value: value < 5,
    ),
    (
        "multipleOf-int",
        {"multipleOf": 3},
        "multipleOf",
        lambda value: value % 3 == 0,
    ),
    (
        "multipleOf-float",
        {"multipleOf": 0.25},
        "multipleOf",
        lambda value: abs(value / 0.25 - round(value / 0.25)) < 1e-9,
    ),
]


class TestSchemaValidateNumber:
    """Numeric constraint keywords over boundary values."""

    def test_number_constraint_matrix(self):
        failures = []
        for schema_name, schema, validator, accepts in _NUMBER_SCHEMAS:
            for value in _NUMBER_VALUES:
                errors = iter_errors(value, schema)
                if accepts(value):
                    if errors:
                        failures.append((schema_name, value, "rejected"))
                elif len(errors) != 1 or errors[0].validator != validator:
                    failures.append((schema_name, value, "bad rejection", errors))
        assert not failures, f"number matrix failures: {failures!r}"

    def test_number_constraints_skip_non_number(self):
        schema = {"minimum": 0, "maximum": 100}
        for value in ("hello", None, True, [], {}):
            assert iter_errors(value, schema) == []


class TestSchemaValidateObject:
    """Object keyword validation."""

    def test_required_present(self):
        schema = {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "required": ["name"],
        }
        assert iter_errors({"name": "Alice"}, schema) == []

    def test_required_missing(self):
        schema = {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "required": ["name"],
        }
        errs = iter_errors({}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "required"

    def test_required_multiple_missing(self):
        schema = {"type": "object", "required": ["a", "b", "c"]}
        errs = iter_errors({"a": 1}, schema)
        assert len(errs) == 2  # b and c missing

    def test_properties_valid(self):
        schema = {"type": "object", "properties": {"age": {"type": "integer"}}}
        assert iter_errors({"age": 25}, schema) == []

    def test_properties_invalid_child(self):
        schema = {"type": "object", "properties": {"age": {"type": "integer"}}}
        errs = iter_errors({"age": "old"}, schema)
        assert len(errs) == 1
        assert errs[0].path == "age"

    def test_additional_properties_false(self):
        schema = {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "additionalProperties": False,
        }
        assert iter_errors({"name": "Alice"}, schema) == []
        errs = iter_errors({"name": "Alice", "extra": 1}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "additionalProperties"

    def test_additional_properties_schema(self):
        schema = {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "additionalProperties": {"type": "integer"},
        }
        assert iter_errors({"name": "Alice", "age": 25}, schema) == []
        errs = iter_errors({"name": "Alice", "age": "old"}, schema)
        assert len(errs) == 1

    def test_pattern_properties(self):
        schema = {
            "type": "object",
            "patternProperties": {"^x-": {"type": "string"}},
        }
        assert iter_errors({"x-custom": "hello"}, schema) == []
        errs = iter_errors({"x-custom": 42}, schema)
        assert len(errs) == 1

    def test_pattern_properties_with_additional(self):
        schema = {
            "type": "object",
            "patternProperties": {"^x-": {"type": "string"}},
            "additionalProperties": False,
        }
        assert iter_errors({"x-ext": "val"}, schema) == []
        errs = iter_errors({"x-ext": "val", "other": 1}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "additionalProperties"

    def test_min_max_properties(self):
        schema = {"type": "object", "minProperties": 1, "maxProperties": 2}
        assert iter_errors({"a": 1}, schema) == []
        errs_min = iter_errors({}, schema)
        assert len(errs_min) == 1
        assert errs_min[0].validator == "minProperties"
        errs_max = iter_errors({"a": 1, "b": 2, "c": 3}, schema)
        assert len(errs_max) == 1
        assert errs_max[0].validator == "maxProperties"


_ARRAY_ITEMS = [1, 2, "x", True, None]
_ARRAY_VALUES = [
    list(combo)
    for size in (0, 1, 2, 3)
    for combo in itertools.product(_ARRAY_ITEMS, repeat=size)
]


def _prefix_items_accept(value: list) -> bool:
    if len(value) > 2:
        return False
    if value and type(value[0]) is not str:
        return False
    if len(value) > 1 and type(value[1]) is not int:
        return False
    return True


# (name, schema, allowed validators, independent acceptance model)
_ARRAY_SCHEMAS = [
    ("minItems", {"minItems": 2}, {"minItems"}, lambda value: len(value) >= 2),
    ("maxItems", {"maxItems": 2}, {"maxItems"}, lambda value: len(value) <= 2),
    (
        "uniqueItems",
        {"uniqueItems": True},
        {"uniqueItems"},
        lambda value: len({(type(item), item) for item in value}) == len(value),
    ),
    (
        "items",
        {"items": {"type": "integer"}},
        {"type"},
        lambda value: all(type(item) is int for item in value),
    ),
    (
        "prefixItems+itemsFalse",
        {
            "prefixItems": [{"type": "string"}, {"type": "integer"}],
            "items": False,
        },
        {"type", "items"},
        _prefix_items_accept,
    ),
    (
        "contains",
        {"contains": {"type": "integer"}},
        {"contains"},
        lambda value: any(type(item) is int for item in value),
    ),
]


class TestSchemaValidateArray:
    """Array keyword validation over bounded array shapes."""

    def test_array_constraint_matrix(self):
        failures = []
        for schema_name, schema, allowed, accepts in _ARRAY_SCHEMAS:
            for value in _ARRAY_VALUES:
                errors = iter_errors(value, schema)
                if accepts(value):
                    if errors:
                        failures.append((schema_name, value, "rejected"))
                else:
                    got = {error.validator for error in errors}
                    if not got or not got <= allowed:
                        failures.append((schema_name, value, "bad rejection", got))
        assert not failures, f"array matrix failures: {failures!r}"

    def test_unique_items_unhashable(self):
        schema = {"uniqueItems": True}
        assert iter_errors([{"a": 1}, {"b": 2}], schema) == []
        errs = iter_errors([{"a": 1}, {"a": 1}], schema)
        assert len(errs) == 1
        assert errs[0].validator == "uniqueItems"


class TestSchemaValidateComposition:
    """Composition keyword validation (allOf, anyOf, oneOf, not)."""

    def test_allof_both_pass(self):
        schema = {
            "allOf": [
                {"type": "object", "properties": {"name": {"type": "string"}}},
                {"required": ["name"]},
            ]
        }
        assert iter_errors({"name": "Alice"}, schema) == []

    def test_allof_one_fails(self):
        schema = {
            "allOf": [
                {"type": "object"},
                {"required": ["name"]},
            ]
        }
        errs = iter_errors({}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "required"

    def test_anyof_one_matches(self):
        schema = {"anyOf": [{"type": "string"}, {"type": "integer"}]}
        assert iter_errors("hello", schema) == []
        assert iter_errors(42, schema) == []

    def test_anyof_none_matches(self):
        schema = {"anyOf": [{"type": "string"}, {"type": "integer"}]}
        errs = iter_errors(3.14, schema)
        assert len(errs) == 1
        assert errs[0].validator == "anyOf"

    def test_oneof_exactly_one(self):
        schema = {"oneOf": [{"type": "string"}, {"type": "integer"}]}
        assert iter_errors("hello", schema) == []

    def test_oneof_none_match(self):
        schema = {"oneOf": [{"type": "string"}, {"type": "integer"}]}
        errs = iter_errors(3.14, schema)
        assert len(errs) == 1
        assert errs[0].validator == "oneOf"
        assert "does not match" in errs[0].message

    def test_oneof_two_match(self):
        schema = {"oneOf": [{"type": "number"}, {"type": "integer"}]}
        errs = iter_errors(42, schema)
        assert len(errs) == 1
        assert errs[0].validator == "oneOf"
        assert "more than one" in errs[0].message

    def test_not_passes(self):
        schema = {"not": {"type": "string"}}
        assert iter_errors(42, schema) == []

    def test_not_fails(self):
        schema = {"not": {"type": "string"}}
        errs = iter_errors("hello", schema)
        assert len(errs) == 1
        assert errs[0].validator == "not"

    def test_nested_composition(self):
        schema = {
            "allOf": [
                {"anyOf": [{"type": "object"}, {"type": "null"}]},
                {
                    "type": "object",
                    "properties": {
                        "status": {
                            "oneOf": [{"const": "active"}, {"const": "inactive"}]
                        }
                    },
                },
            ]
        }
        assert iter_errors({"status": "active"}, schema) == []
        errs = iter_errors({"status": "unknown"}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "oneOf"

    def test_if_then_else(self):
        schema = {
            "type": "object",
            "properties": {"kind": {"type": "string"}, "value": {}},
            "if": {"properties": {"kind": {"const": "number"}}},
            "then": {"properties": {"value": {"type": "number"}}},
            "else": {"properties": {"value": {"type": "string"}}},
        }
        assert iter_errors({"kind": "number", "value": 42}, schema) == []
        assert iter_errors({"kind": "text", "value": "hello"}, schema) == []
        errs = iter_errors({"kind": "number", "value": "not a number"}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "type"


class TestSchemaValidateRef:
    """$ref resolution before validation."""

    def test_ref_resolved_before_validation(self):
        schema = {
            "type": "object",
            "properties": {"user": {"$ref": "#/$defs/User"}},
            "$defs": {
                "User": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"],
                }
            },
        }
        assert iter_errors({"user": {"name": "Alice"}}, schema) == []
        errs = iter_errors({"user": {}}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "required"

    def test_ref_with_allof_composition(self):
        schema = {
            "allOf": [
                {"$ref": "#/$defs/Base"},
                {"properties": {"extra": {"type": "boolean"}}},
            ],
            "$defs": {
                "Base": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"],
                }
            },
        }
        assert iter_errors({"name": "Alice", "extra": True}, schema) == []

    def test_circular_ref_does_not_hang(self):
        schema = {
            "type": "object",
            "properties": {
                "child": {"$ref": "#"},
            },
        }
        # Should not hang — circular $ref is broken by resolve_refs
        errs = iter_errors({"child": {"child": {}}}, schema)
        assert isinstance(errs, list)


class TestSchemaValidateBooleanSchema:
    """Boolean schema (true/false) validation."""

    def test_true_accepts_anything(self):
        assert iter_errors("anything", True) == []
        assert iter_errors(42, True) == []
        assert iter_errors(None, True) == []
        assert iter_errors({"a": [1]}, True) == []

    def test_false_rejects_everything(self):
        for value in ("anything", 42, None, {}, [], True, False):
            errs = iter_errors(value, False)
            assert len(errs) == 1, f"Expected 1 error for {value!r}"
            assert errs[0].validator == "false_schema"


class TestSchemaValidateErrorModel:
    """Error detail and exception model."""

    def test_error_path_nested_object(self):
        schema = {
            "type": "object",
            "properties": {
                "user": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                }
            },
        }
        errs = iter_errors({"user": {"name": 42}}, schema)
        assert len(errs) == 1
        assert errs[0].path == "user.name"

    def test_error_path_array_item(self):
        schema = {"type": "array", "items": {"type": "integer"}}
        errs = iter_errors([1, "two", 3], schema)
        assert len(errs) == 1
        assert errs[0].path == "[1]"

    def test_error_path_deeply_nested(self):
        schema = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {"value": {"type": "number"}},
                    },
                }
            },
        }
        errs = iter_errors({"data": [{"value": 1}, {"value": "bad"}]}, schema)
        assert len(errs) == 1
        assert errs[0].path == "data[1].value"

    def test_error_schema_path_present(self):
        schema = {
            "type": "object",
            "properties": {"age": {"type": "integer", "minimum": 0}},
        }
        errs = iter_errors({"age": -1}, schema)
        assert len(errs) == 1
        assert "minimum" in errs[0].schema_path

    def test_multiple_errors_collected(self):
        schema = {
            "type": "object",
            "properties": {"a": {"type": "string"}, "b": {"type": "integer"}},
            "required": ["a", "b"],
        }
        errs = iter_errors({}, schema)
        assert len(errs) == 2  # two required fields missing

    def test_schema_validation_error_message_format(self):
        schema = {"type": "string"}
        try:
            schema_validate(42, schema)
            assert False, "Should have raised"
        except SchemaValidationError as exc:
            assert "1 schema validation error(s)" in str(exc)
            assert len(exc.errors) == 1

    def test_schema_validation_error_truncates_many(self):
        schema = {"type": "object", "required": list("abcdefgh")}
        try:
            schema_validate({}, schema)
        except SchemaValidationError as exc:
            assert len(exc.errors) == 8
            assert "... and 3 more" in str(exc)

    def test_error_detail_is_frozen(self):
        errs = iter_errors(42, {"type": "string"})
        with pytest.raises(AttributeError):
            errs[0].path = "mutated"

    def test_schema_validate_passes_silently(self):
        schema_validate("hello", {"type": "string"})  # no exception


class TestSchemaValidateEdgeCases:
    """Edge cases and special scenarios."""

    def test_empty_schema(self):
        assert iter_errors("anything", {}) == []
        assert iter_errors(None, {}) == []

    def test_schema_with_no_type(self):
        schema = {"minLength": 3}
        assert iter_errors("abcd", schema) == []
        errs = iter_errors("ab", schema)
        assert len(errs) == 1
        # Non-string values should pass (minLength doesn't apply)
        assert iter_errors(42, schema) == []

    def test_none_instance_against_object_schema(self):
        schema = {"type": "object", "properties": {"name": {"type": "string"}}}
        errs = iter_errors(None, schema)
        assert len(errs) == 1
        assert errs[0].validator == "type"

    def test_deeply_nested_objects(self):
        schema: dict = {"type": "object", "properties": {"child": {}}}
        # Build a 10-level nested schema
        inner = schema
        for _ in range(10):
            inner["properties"]["child"] = {
                "type": "object",
                "properties": {"child": {}},
            }
            inner = inner["properties"]["child"]
        inner["properties"]["child"] = {"type": "string"}

        # Build matching data
        data: dict = {"child": {}}
        inner_data = data
        for _ in range(10):
            inner_data["child"] = {"child": {}}
            inner_data = inner_data["child"]
        inner_data["child"] = "leaf"

        assert iter_errors(data, schema) == []

    def test_nullable_in_anyof_pattern(self):
        schema = {"anyOf": [{"type": "string"}, {"type": "null"}]}
        assert iter_errors(None, schema) == []
        assert iter_errors("hello", schema) == []
        errs = iter_errors(42, schema)
        assert len(errs) == 1

    def test_additional_properties_with_no_properties(self):
        schema = {"type": "object", "additionalProperties": {"type": "string"}}
        assert iter_errors({"any": "value"}, schema) == []
        errs = iter_errors({"any": 42}, schema)
        assert len(errs) == 1

    def test_empty_required_array(self):
        schema = {"type": "object", "required": []}
        assert iter_errors({}, schema) == []

    def test_empty_allof(self):
        schema = {"allOf": []}
        assert iter_errors("anything", schema) == []

    def test_items_with_empty_array(self):
        schema = {"type": "array", "items": {"type": "integer"}}
        assert iter_errors([], schema) == []

    def test_combined_constraints(self):
        schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string", "minLength": 1, "maxLength": 50},
                "age": {"type": "integer", "minimum": 0, "maximum": 150},
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "minItems": 1,
                    "uniqueItems": True,
                },
            },
            "required": ["name", "age"],
        }
        valid = {"name": "Alice", "age": 30, "tags": ["admin"]}
        assert iter_errors(valid, schema) == []

        invalid = {"name": "", "age": -1, "tags": ["a", "a"]}
        errs = iter_errors(invalid, schema)
        assert len(errs) == 3  # minLength, minimum, uniqueItems


class TestSchemaValidateTypeAwareEquality:
    """Type-aware equality for enum, const, and uniqueItems."""

    @staticmethod
    def _validators(value, schema) -> list[str]:
        return [error.validator for error in iter_errors(value, schema)]

    def test_bool_and_int_are_distinct_everywhere(self):
        failures = []
        for boolean, integer in ((True, 1), (False, 0)):
            cases = [
                ({"enum": [integer]}, boolean, "enum"),
                ({"enum": [boolean]}, integer, "enum"),
                ({"const": boolean}, integer, "const"),
                ({"const": integer}, boolean, "const"),
            ]
            for schema, value, validator in cases:
                if self._validators(value, schema) != [validator]:
                    failures.append((schema, value, "not rejected"))
            if self._validators([boolean, integer], {"uniqueItems": True}) != []:
                failures.append(([boolean, integer], "uniqueItems", "rejected"))
        assert not failures, f"type-aware equality failures: {failures!r}"

    def test_bool_matches_bool(self):
        assert iter_errors(True, {"enum": [True, False]}) == []
        assert iter_errors(True, {"const": True}) == []
        assert self._validators([True, True], {"uniqueItems": True}) == ["uniqueItems"]


class TestSchemaValidateBooleanSubSchemas:
    """Boolean sub-schemas in properties and patternProperties."""

    def test_property_false_rejects(self):
        schema = {"type": "object", "properties": {"x": False}}
        errs = iter_errors({"x": 1}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "false_schema"

    def test_property_true_accepts(self):
        schema = {"type": "object", "properties": {"x": True}}
        assert iter_errors({"x": "anything"}, schema) == []

    def test_pattern_property_false_rejects(self):
        schema = {"type": "object", "patternProperties": {"^x-": False}}
        errs = iter_errors({"x-custom": "val"}, schema)
        assert len(errs) == 1
        assert errs[0].validator == "false_schema"


class TestSchemaValidateResolved:
    """The resolved=True flag skips redundant $ref resolution."""

    def test_resolved_matches_default(self):
        schema = {
            "type": "object",
            "properties": {"user": {"$ref": "#/$defs/User"}},
            "$defs": {
                "User": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"],
                }
            },
        }
        resolved = resolve_refs(schema)
        instance = {"user": {"name": "Alice"}}
        assert iter_errors(instance, schema) == []
        assert iter_errors(instance, resolved, resolved=True) == []

    def test_resolved_catches_errors(self):
        schema = {
            "type": "object",
            "properties": {"user": {"$ref": "#/$defs/User"}},
            "$defs": {
                "User": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"],
                }
            },
        }
        resolved = resolve_refs(schema)
        errs_default = iter_errors({"user": {}}, schema)
        errs_resolved = iter_errors({"user": {}}, resolved, resolved=True)
        assert len(errs_default) == len(errs_resolved) == 1
        assert errs_default[0].validator == errs_resolved[0].validator

    def test_schema_validate_resolved(self):
        resolved = resolve_refs({"type": "string"})
        schema_validate("hello", resolved, resolved=True)
        try:
            schema_validate(42, resolved, resolved=True)
            assert False, "Should have raised"
        except SchemaValidationError:
            pass

    def test_resolve_once_validate_many(self):
        schema = resolve_refs(
            {
                "type": "object",
                "properties": {"n": {"type": "integer", "minimum": 0}},
                "required": ["n"],
            }
        )
        items = [{"n": i} for i in range(10)]
        for item in items:
            assert iter_errors(item, schema, resolved=True) == []
        errs = iter_errors({"n": -1}, schema, resolved=True)
        assert len(errs) == 1
        assert errs[0].validator == "minimum"


_REFERENCE_SCHEMAS = [
    {},
    {"type": "string"},
    {"type": "integer"},
    {"type": "number"},
    {"type": "boolean"},
    {"type": "null"},
    {"type": "array"},
    {"type": "object"},
    {"type": ["string", "null"]},
    {"type": ["string", "integer"]},
    {"enum": ["red", "green"]},
    {"const": "red"},
    {"type": "string", "minLength": 2},
    {"type": "string", "maxLength": 3},
    {"type": "string", "minLength": 2, "maxLength": 5},
    {"type": "string", "pattern": "^[a-z]+$"},
    {"type": "number", "minimum": 0},
    {"type": "number", "maximum": 10},
    {"type": "number", "exclusiveMinimum": 0},
    {"type": "number", "exclusiveMaximum": 10},
    {"type": "array", "items": {"type": "integer"}},
    {"type": "array", "minItems": 2},
    {"type": "array", "maxItems": 2},
    {"type": "array", "uniqueItems": True},
    {
        "type": "object",
        "properties": {"a": {"type": "integer"}},
        "required": ["a"],
    },
    {
        "type": "object",
        "properties": {"a": {"type": "integer"}},
        "additionalProperties": False,
    },
    {"type": "object", "minProperties": 1},
    {"type": "object", "maxProperties": 1},
    {"anyOf": [{"type": "string"}, {"type": "integer"}]},
    {"oneOf": [{"type": "string"}, {"type": "integer"}]},
    {"allOf": [{"type": "object"}, {"required": ["a"]}]},
    {"not": {"type": "string"}},
    {
        "if": {"type": "object", "properties": {"kind": {"const": "n"}}},
        "then": {"type": "object", "properties": {"v": {"type": "number"}}},
    },
]

_REFERENCE_INSTANCES = [
    "hello",
    "red",
    "",
    "ABC",
    0,
    1,
    -1,
    3.14,
    True,
    False,
    None,
    [1, 2],
    [1, "x"],
    [],
    ["a", "a"],
    [True, 1],
    {"a": 1},
    {"a": "x"},
    {},
    {"kind": "n", "v": 1},
    {"kind": "t", "v": "s"},
]


class TestSchemaValidateVsReference:
    """Compare our validation against the jsonschema PyPI package."""

    @pytest.fixture(autouse=True)
    def _import_reference(self):
        # Import real jsonschema PyPI by temporarily filtering our dir from path
        saved_path = sys.path[:]
        sys.path = [
            p for p in sys.path if os.path.abspath(p) != os.path.abspath(_this_dir)
        ]
        # Evict our local module
        sys.modules.pop("jsonschema", None)
        for k in list(sys.modules):
            if k.startswith("jsonschema."):
                sys.modules.pop(k, None)
        try:
            import jsonschema as ref

            if not hasattr(ref, "Draft202012Validator"):
                raise ImportError("Not the real jsonschema")
            self.ref_validator_cls = ref.Draft202012Validator
        except ImportError:
            pytest.skip("jsonschema PyPI not installed")
        finally:
            sys.path = saved_path
            # Clean up real jsonschema from modules
            sys.modules.pop("jsonschema", None)
            for k in list(sys.modules):
                if k.startswith("jsonschema."):
                    sys.modules.pop(k, None)

    def _both_agree(self, instance, schema):
        """Assert both implementations agree on validity."""
        ours = iter_errors(instance, schema)
        ref_valid = self.ref_validator_cls(schema).is_valid(instance)

        our_valid = len(ours) == 0
        ours_s = "valid" if our_valid else "invalid"
        ref_s = "valid" if ref_valid else "invalid"
        assert our_valid == ref_valid, (
            f"Disagreement on {instance!r}: ours={ours_s}, ref={ref_s}"
        )

    def test_generated_schema_instance_matrix(self):
        """Every schema × instance pair agrees with the reference validator."""
        failures = []
        for schema in _REFERENCE_SCHEMAS:
            validator = self.ref_validator_cls(schema)
            for instance in _REFERENCE_INSTANCES:
                ours = iter_errors(instance, schema)
                ref_valid = validator.is_valid(instance)
                if (not ours) != ref_valid:
                    failures.append(
                        (
                            schema,
                            instance,
                            [error.validator for error in ours],
                            ref_valid,
                        )
                    )
        assert not failures, f"{len(failures)} reference disagreements: {failures!r}"

    def test_openapi_style_schema(self):
        schema = {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string", "minLength": 1},
                "email": {"type": "string", "pattern": "^.+@.+$"},
                "role": {"enum": ["admin", "user", "guest"]},
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "uniqueItems": True,
                },
            },
            "required": ["id", "name", "email", "role"],
        }
        valid = {
            "id": 1,
            "name": "Alice",
            "email": "a@b.com",
            "role": "admin",
            "tags": ["dev"],
        }
        self._both_agree(valid, schema)
        invalid = {"id": "one", "name": "", "email": "bad", "role": "superuser"}
        self._both_agree(invalid, schema)


class TestPatternMatcher:
    """The ``pattern_matcher`` hook bounds regex execution for untrusted schemas."""

    def test_default_matches_re_search(self):
        """Omitting the hook and passing ``None`` are the same path."""
        schema = {"type": "string", "pattern": "^[a-z]+$"}
        default = iter_errors("ABC", schema)
        explicit_none = iter_errors("ABC", schema, pattern_matcher=None)
        assert default == explicit_none
        assert [e.validator for e in default] == ["pattern"]

    def test_matcher_is_called_with_pattern_and_text(self):
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return True

        schema = {"type": "string", "pattern": "^x$"}
        assert iter_errors("anything", schema, pattern_matcher=matcher) == []
        assert calls == [("^x$", "anything")]

    def test_matcher_has_re_search_semantics(self):
        """The hook is a partial match, so a substring pattern still matches."""
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return re.search(pattern, text) is not None

        schema = {"type": "string", "pattern": "b"}
        assert iter_errors("abc", schema, pattern_matcher=matcher) == []
        assert calls == [("b", "abc")]

    def test_matcher_rejection_is_a_pattern_error(self):
        def never(pattern: str, text: str) -> bool:
            return False

        errors = iter_errors(
            "abc", {"type": "string", "pattern": "abc"}, pattern_matcher=never
        )
        assert [e.validator for e in errors] == ["pattern"]

    def test_matcher_is_used_for_pattern_properties(self):
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return text.startswith("x-")

        schema = {
            "type": "object",
            "patternProperties": {"opaque": {"type": "integer"}},
        }
        errors = iter_errors({"x-n": "not an int"}, schema, pattern_matcher=matcher)
        assert calls == [("opaque", ""), ("opaque", "x-n")]
        assert [e.validator for e in errors] == ["type"]

    def test_pattern_property_pattern_is_checked_on_an_empty_object(self):
        """A schema error must not depend on the instance having keys."""
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return True

        schema = {"type": "object", "patternProperties": {"^x-": {}}}
        assert iter_errors({}, schema, pattern_matcher=matcher) == []
        assert calls == [("^x-", "")]

    def test_invalid_pattern_property_raises_for_an_empty_object(self):
        """Matches the pre-hook behaviour: ``re.compile`` ran before the loop."""
        schema = {"type": "object", "patternProperties": {"(": {}}}
        with pytest.raises(re.error):
            iter_errors({}, schema)

    def test_default_pattern_properties_unchanged(self):
        schema = {"type": "object", "patternProperties": {"^x-": {"type": "string"}}}
        assert iter_errors({"x-a": "ok", "y": 1}, schema) == []
        assert [e.validator for e in iter_errors({"x-a": 1}, schema)] == ["type"]

    def test_matcher_reaches_nested_composition(self):
        """Nested properties and ``anyOf`` branches share the hook."""
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return pattern == "^b$"

        schema = {
            "type": "object",
            "properties": {
                "items": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {"type": "string", "pattern": "^a$"},
                            {"type": "string", "pattern": "^b$"},
                        ]
                    },
                }
            },
        }
        assert iter_errors({"items": ["z"]}, schema, pattern_matcher=matcher) == []
        assert calls == [("^a$", "z"), ("^b$", "z")]

    def test_schema_validate_forwards_the_matcher(self):
        calls: list[tuple[str, str]] = []

        def matcher(pattern: str, text: str) -> bool:
            calls.append((pattern, text))
            return False

        with pytest.raises(SchemaValidationError):
            schema_validate(
                "abc", {"type": "string", "pattern": "abc"}, pattern_matcher=matcher
            )
        assert calls == [("abc", "abc")]

    def test_matcher_exceptions_propagate(self):
        """A bounded matcher's ``TimeoutError`` is not swallowed or re-wrapped."""

        def matcher(pattern: str, text: str) -> bool:
            raise TimeoutError("regex timed out")

        with pytest.raises(TimeoutError, match="regex timed out"):
            iter_errors(
                "abc", {"type": "string", "pattern": "abc"}, pattern_matcher=matcher
            )
        with pytest.raises(TimeoutError, match="regex timed out"):
            iter_errors(
                "abc",
                {"anyOf": [{"type": "string", "pattern": "abc"}]},
                pattern_matcher=matcher,
            )
        with pytest.raises(TimeoutError, match="regex timed out"):
            schema_validate(
                {"k": "abc"},
                {
                    "type": "object",
                    "properties": {"k": {"type": "string", "pattern": "abc"}},
                },
                pattern_matcher=matcher,
            )

    def test_pattern_matcher_is_keyword_only(self):
        with pytest.raises(TypeError):
            iter_errors("abc", {"pattern": "abc"}, False, lambda p, t: True)  # noqa: E501


class TestBooleanReferenceAndArraySubschemas:
    def test_boolean_defs_are_preserved_and_enforced(self):
        with pytest.raises(SchemaValidationError):
            schema_validate({}, {"$defs": {"no": False}, "$ref": "#/$defs/no"})
        assert iter_errors({}, {"$defs": {"yes": True}, "$ref": "#/$defs/yes"}) == []

    def test_boolean_prefix_items_false_is_enforced(self):
        with pytest.raises(SchemaValidationError):
            schema_validate([1], {"prefixItems": [False]})

    def test_false_contains_rejects_nonempty_array(self):
        with pytest.raises(SchemaValidationError):
            schema_validate([1], {"contains": False})

    def test_false_ref_sibling_allof_does_not_overwrite_false(self):
        schema = {
            "$defs": {"no": False},
            "$ref": "#/$defs/no",
            "allOf": [{"type": "object"}],
        }
        resolved = resolve_refs(schema)
        assert iter_errors({}, resolved, resolved=True)
        assert iter_errors("not-an-object", resolved, resolved=True)
        with pytest.raises(SchemaValidationError):
            schema_validate({}, schema)

    def test_merge_allof_false_constraint_rejects_everything(self):
        result = merge_allof({"allOf": [False]})
        assert iter_errors("value", result)
        assert iter_errors(1, result)

    def test_merge_allof_false_with_dict_constraint_stays_false(self):
        result = merge_allof({"allOf": [False, {"type": "string"}]})
        assert iter_errors("ok", result)
        assert iter_errors(1, result)

    def test_merge_allof_true_constraint_is_noop(self):
        result = merge_allof({"allOf": [True, {"type": "string"}]})
        assert iter_errors("ok", result) == []
        assert iter_errors(1, result)

    def test_flatten_schema_preserves_false_allof(self):
        result = flatten_schema({"allOf": [False]})
        assert iter_errors("anything", result)
        assert iter_errors({}, result)

    def test_flatten_false_ref_with_sibling_allof_rejects(self):
        result = flatten_schema(
            {
                "$defs": {"no": False},
                "$ref": "#/$defs/no",
                "allOf": [{"type": "object"}],
            }
        )
        assert iter_errors({}, result)
        assert iter_errors("value", result)

    def test_boolean_anyof_false_and_string_simplifies(self):
        result = simplify_unions({"anyOf": [False, {"type": "string"}]})
        assert iter_errors("ok", result) == []
        assert iter_errors(1, result)

    def test_boolean_anyof_all_false_rejects(self):
        result = simplify_unions({"anyOf": [False, False]})
        assert iter_errors("anything", result)

    def test_flatten_boolean_anyof_true_accepts_everything(self):
        result = flatten_schema({"anyOf": [True, {"type": "string"}]})
        assert iter_errors(1, result) == []
        assert iter_errors("ok", result) == []

    def test_merge_allof_false_property_dominates(self):
        schema = {
            "allOf": [
                {"properties": {"a": False}},
                {"properties": {"a": {"type": "string"}}},
            ]
        }
        result = merge_allof(schema)
        assert iter_errors({"a": "x"}, result)
        assert iter_errors({}, result) == []
        reversed_result = merge_allof(
            {
                "allOf": [
                    {"properties": {"a": {"type": "string"}}},
                    {"properties": {"a": False}},
                ]
            }
        )
        assert iter_errors({"a": "x"}, reversed_result)
        assert iter_errors({}, reversed_result) == []

    def test_flatten_false_property_dominates(self):
        result = flatten_schema(
            {
                "allOf": [
                    {"properties": {"a": False}},
                    {"properties": {"a": {"type": "string"}}},
                ]
            }
        )
        assert iter_errors({"a": "x"}, result)
        assert iter_errors({}, result) == []

    def test_merge_allof_true_property_is_identity(self):
        for schema in (
            {
                "allOf": [
                    {"properties": {"a": True}},
                    {"properties": {"a": {"type": "string"}}},
                ]
            },
            {
                "allOf": [
                    {"properties": {"a": {"type": "string"}}},
                    {"properties": {"a": True}},
                ]
            },
        ):
            result = merge_allof(schema)
            assert iter_errors({"a": "ok"}, result) == []
            assert iter_errors({"a": 1}, result)

    def test_boolean_anyof_false_and_null_rejects_non_null(self):
        for simplify in (simplify_unions, flatten_schema):
            result = simplify({"anyOf": [False, {"type": "null"}]})
            assert iter_errors(None, result) == []
            assert iter_errors(1, result)
            assert iter_errors("x", result)

    def test_flatten_all_null_anyof_preserves_null_only(self):
        result = flatten_schema({"anyOf": [{"type": "null"}]})
        assert iter_errors(None, result) == []
        assert iter_errors(1, result)
        assert iter_errors("x", result)

    def test_boolean_anyof_true_preserves_sibling_oneof(self):
        for simplify in (simplify_unions, flatten_schema):
            result = simplify({"anyOf": [True], "oneOf": [{"type": "string"}]})
            assert iter_errors("ok", result) == []
            assert iter_errors(1, result)

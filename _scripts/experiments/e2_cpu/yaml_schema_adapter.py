"""Staged YAML and JSON Schema cells. prepare() is untimed; call() is timed."""

import ast
import functools
import hashlib
import importlib
import inspect
import json
import os
import re
import sys
from dataclasses import dataclass
from importlib.metadata import distributions
from pathlib import Path

from e2_common import Ineligible

BENCH_HASH = {
    "yaml": "c98f1ac7897daec18c6e864dd36538debc59716f77e39cf7be9ce5f68a7e27e9",
    "jsonschema": "8a28cc5505e9b28dcc09e668a94e0ba73f66b846c4285208edc6c3549ef0ee0c",
}


def _encode(value):
    return json.dumps(
        value, ensure_ascii=False, allow_nan=False, separators=(",", ":")
    ).encode()


def _tree(value, ordered, seen):
    t = type(value)
    if t in (dict, list):
        if id(value) in seen:
            raise ValueError("Cycle or alias outside typed-tree contract")
        seen.add(id(value))
    if t is dict:
        items = [
            (_tree(k, ordered, seen), _tree(v, ordered, seen)) for k, v in value.items()
        ]
        if not ordered:
            items.sort(key=lambda pair: _encode(pair[0]))
        return ["dict", items]
    if t is list:
        return ["list", [_tree(v, ordered, seen) for v in value]]
    if value is None or t in (bool, str, int, float):
        return [t.__name__, value]
    raise TypeError(f"Unsupported value in frozen fixture: {t}")


def _digest(value, ordered=True):
    return hashlib.sha256(_encode(_tree(value, ordered, set()))).hexdigest()


def _load(ctx, module, label, dist_name, version):
    suite = ctx / "work" / "suite" / module / f"test_{module}_benchmark.py"
    text = suite.read_bytes()
    if hashlib.sha256(text).hexdigest() != BENCH_HASH[module]:
        raise ValueError(f"Unexpected suite bytes: {suite}")
    root = ctx / "work" / "deploy" / module
    vendor_root = root / "vendor"
    ref_root = root / label
    sys.path[:0] = [str(vendor_root), str(ref_root)]
    vendor = importlib.import_module(f"vend.{module}")
    ref = importlib.import_module(module)
    info = [
        d
        for d in distributions(path=[str(ref_root)])
        if d.metadata["Name"].lower() == dist_name.lower()
    ]
    if len(info) != 1 or info[0].version != version:
        raise ValueError(f"Expected staged {dist_name}=={version}")
    origins = {"version": version, "suite_sha256": BENCH_HASH[module]}
    for name, obj, expected in [
        ("vendor", vendor, vendor_root),
        ("reference", ref, ref_root),
    ]:
        path = Path(obj.__file__).resolve()
        if not path.is_relative_to(expected.resolve()):
            raise ValueError(f"Wrong import for {name}: {path}")
        origins[name] = str(path)
    return suite, ast.parse(text, filename=str(suite)), vendor, ref, origins


def _run_statements(tree, predicate, suite, env):
    statements = [node for node in tree.body if predicate(node)]
    code = compile(ast.Module(body=statements, type_ignores=[]), str(suite), "exec")
    exec(code, env)


def _assigned(node):
    if (
        isinstance(node, ast.Assign)
        and len(node.targets) == 1
        and isinstance(node.targets[0], ast.Name)
    ):
        return node.targets[0].id
    return ""


@dataclass
class Cell:
    call: object
    check: object

    def close(self):
        """Nothing to tear down in a process dedicated to one cell."""


def _function_file(function, required_dir):
    path = Path(inspect.getfile(function)).resolve()
    if not path.is_relative_to(required_dir.resolve()):
        raise ValueError(f"Wrong callable origin: {path}")
    return str(path)


def _yaml_fixture(operation, tree, suite, vendor, ref):
    env = dict(
        __file__=str(suite), os=os, zd_load=vendor.load, _pyyaml_safe_load=ref.safe_load
    )
    # Execute only the unmodified fixture declarations in the hash-pinned AST.
    if operation.startswith("TestScaleCurve/"):
        match = re.fullmatch(r"TestScaleCurve/(load|dump)\[([^\]]+)\]", operation)
        if not match:
            raise ValueError(operation)
        _run_statements(
            tree,
            lambda n: (
                isinstance(n, ast.FunctionDef)
                and n.name == "_make_yaml_doc"
                or _assigned(n) == "_SCALE_PARAMS"
            ),
            suite,
            env,
        )
        n = {label: size for size, label in env["_SCALE_PARAMS"]}[match[2]]
        doc = env["_make_yaml_doc"](n)
        return (doc if match[1] == "load" else vendor.load(doc)), match[1], False
    if operation.startswith("TestFixture"):
        match = re.fullmatch(
            r"TestFixture(Load|Dump)(GithubActions|DockerCompose|K8sDeployment)",
            operation,
        )
        if not match:
            raise ValueError(operation)
        name = {
            "GithubActions": "github-actions",
            "DockerCompose": "docker-compose",
            "K8sDeployment": "k8s-deployment",
        }[match[2]]
        _run_statements(
            tree,
            lambda n: (
                isinstance(n, (ast.Assign, ast.AnnAssign, ast.FunctionDef))
                and 158 <= n.lineno <= 201
            ),
            suite,
            env,
        )
        if match[1] == "Dump":
            return env["_get_fixture_data"](name), "dump", False
        return env["_get_fixture"](name), "load", name == "k8s-deployment"
    match = re.fullmatch(r"Test(Load|Dump)(Small|Medium|Large)", operation)
    if not match:
        raise ValueError(operation)
    _run_statements(
        tree,
        lambda n: (
            40 <= n.lineno <= 105
            and isinstance(n, (ast.Assign, ast.For))
            and _assigned(n) != "_this_dir"
        ),
        suite,
        env,
    )
    key = match[2].upper() + ("_DATA" if match[1] == "Dump" else "")
    return env[key], match[1].lower(), False


def prepare_yaml(ctx, operation, variant):
    suite, tree, vendor, ref, origins = _load(ctx, "yaml", "pyyaml", "PyYAML", "6.0.3")
    arg, action, multi = _yaml_fixture(operation, tree, suite, vendor, ref)
    digest = _digest(arg)
    root = ctx / "work" / "deploy" / "yaml"
    if variant not in ("safe", "c-safe", "vendor"):
        raise ValueError(variant)
    if variant == "c-safe":
        cls = ref.CSafeDumper if action == "dump" else ref.CSafeLoader
        if not ref.__with_libyaml__:
            raise ValueError("C-backed PyYAML required")
        origins["c_dispatch"] = _function_file(cls, root / "pyyaml")
        native = importlib.import_module("yaml._yaml")
        origins["c_extension"] = _function_file(native, root / "pyyaml")
    options = {}
    reader = ref.safe_load_all if multi else ref.safe_load
    if action == "dump":
        fn = {"vendor": vendor.dump, "safe": ref.safe_dump, "c-safe": ref.dump}[variant]
        if variant != "vendor":
            options["default_flow_style"] = False
        if variant == "c-safe":
            options["Dumper"] = cls
    else:
        if multi:
            fn = {
                "vendor": vendor.load_all,
                "safe": ref.safe_load_all,
                "c-safe": ref.load_all,
            }[variant]
        else:
            fn = {"vendor": vendor.load, "safe": ref.safe_load, "c-safe": ref.load}[
                variant
            ]
        if variant == "c-safe":
            options["Loader"] = cls
    origins["timed_callable"] = _function_file(
        fn, root / ("vendor" if variant == "vendor" else "pyyaml")
    )
    base = functools.partial(fn, arg, **options)
    call = (lambda: list(base())) if multi else base
    expected = _digest(
        arg if action == "dump" else (list(reader(arg)) if multi else reader(arg)),
        ordered=False,
    )

    def check():
        try:
            result = call()
        except (ValueError, vendor.YAMLError, ref.YAMLError) as exc:
            raise Ineligible(f"YAML timed call rejected fixture: {exc}") from exc
        if action == "dump":
            if type(result) is not str:
                raise Ineligible("Dumper did not return text")
            try:
                result = ref.safe_load(result)
            except ref.YAMLError as exc:
                raise Ineligible(f"Safe reader rejected dump: {exc}") from exc
        actual = _digest(result, ordered=False)
        if actual != expected or _digest(arg) != digest:
            raise Ineligible(f"YAML mismatch: expected={expected} actual={actual}")
        return dict(
            fixture_hash=digest,
            origins=origins,
            contract_id=f"yaml-{action}-typed-v1",
            result_hash=actual,
            input_mutated=False,
        )

    return Cell(call, check)


def prepare_jsonschema(ctx, operation, variant):
    suite, tree, vendor, ref, origins = _load(
        ctx, "jsonschema", "jsonschema", "jsonschema", "4.23.0"
    )
    sizes = {"TestBenchValidateMedium": "MEDIUM", "TestBenchValidateLarge": "LARGE"}
    size = sizes[operation]
    env = dict(resolve_refs=vendor.resolve_refs)
    names = {f"{size}_SCHEMA", f"{size}_INSTANCE", f"_{size}_RESOLVED"}
    _run_statements(tree, lambda node: _assigned(node) in names, suite, env)
    instance, schema = env[f"{size}_INSTANCE"], env[f"_{size}_RESOLVED"]
    digest = _digest([instance, schema])
    base = ctx / "work" / "deploy" / "jsonschema"

    def setup():
        cls = ref.validators.validator_for(schema)
        cls.check_schema(schema)
        return cls(schema)

    if variant == "vendor":
        validate = functools.partial(
            vendor.schema_validate, schema=schema, resolved=True
        )
        origins["timed_callable"] = _function_file(
            vendor.schema_validate, base / "vendor"
        )
        error_type = vendor.SchemaValidationError
    else:
        error_type = ref.exceptions.ValidationError
        if variant == "top-level":
            validate = functools.partial(ref.validate, schema=schema)
            origins["timed_callable"] = _function_file(
                ref.validate, base / "jsonschema"
            )
        elif variant in ("reused", "setup"):
            validate = setup().validate
            origins["validator_for"] = _function_file(
                ref.validators.validator_for, base / "jsonschema"
            )
            origins["validator_method"] = _function_file(validate, base / "jsonschema")
        else:
            raise ValueError(variant)
    call = setup if variant == "setup" else functools.partial(validate, instance)

    def check():
        method = call().validate if variant == "setup" else validate
        if method(instance) is not None:
            raise Ineligible("Validation of positive instance did not return None")
        try:
            method(None)
        except error_type as exc:
            error = f"{type(exc).__module__}.{type(exc).__qualname__}"
        else:
            raise Ineligible("Validation accepted invalid null root")
        if digest != _digest([instance, schema]):
            raise Ineligible("Schema or instance was mutated")
        return dict(
            fixture_hash=digest,
            origins=origins,
            contract_id="schema-object-validation-v1",
            result_hash=_digest([None, "null root rejected"]),
            valid_result=None,
            null_error=error,
            input_mutated=False,
        )

    return Cell(call, check)

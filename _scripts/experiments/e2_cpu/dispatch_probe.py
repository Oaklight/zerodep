"""Untimed AES path witness for use inside a future isolated E2 worker."""

import hashlib
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch


class _CountCalls:
    def __init__(self, fn):
        self.fn = fn
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        return self.fn(*args, **kwargs)


def witness(module, public_name, args, expected, backend, locked_source_sha256):
    """Exercise the worker's callable once and return it with an untimed path record.

    Use the actual fixture and an independently checked expected result. Instrument
    primitives only during this witness. Run before and after timing in a process
    dedicated to one backend. No other threads may use the module here.
    """
    path = Path(module.__file__).resolve()
    if hashlib.sha256(path.read_bytes()).hexdigest() != locked_source_sha256:
        raise ValueError(f"AES source drift: {path}")
    if backend not in {"openssl", "forced-python"} or not public_name.startswith(
        "aes_"
    ):
        raise ValueError((backend, public_name))
    public = getattr(module, public_name)
    forced = getattr(module, "_py_" + public_name)
    if backend == "openssl":
        if module.BACKEND != "openssl" or public is not getattr(
            module, "_ssl_" + public_name
        ):
            raise ValueError("public API did not bind to libcrypto")
        owner, names = module._lib, ("EVP_EncryptUpdate", "EVP_DecryptUpdate")
        fn = public
    else:
        owner, names = module, ("_encrypt_block", "_decrypt_block")
        fn = forced
    counts = {n: _CountCalls(getattr(owner, n)) for n in names}
    with ExitStack() as stack:
        for name, counter in counts.items():
            stack.enter_context(patch.object(owner, name, counter))
        value = fn(*args)
    if not any(c.count for c in counts.values()):
        raise ValueError(f"no {backend} primitive witnessed for {public_name}")
    if type(value) is not type(expected) or value != expected:
        raise ValueError(f"wrong AES result for {backend}/{public_name}")
    return fn, {
        "path": str(path),
        "public": public.__name__,
        "called": fn.__name__,
        "backend": backend,
        "libcrypto": str(module._lib._name) if backend == "openssl" else None,
        "counts": {n: c.count for n, c in counts.items()},
    }

"""Benchmark: zerodep AES pure-Python and OpenSSL paths (no pycryptodome)."""

import hashlib
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "aes"))

from aes import (
    _py_aes_cbc_decrypt as pure_cbc_decrypt,
)
from aes import (
    _py_aes_cbc_encrypt as pure_cbc_encrypt,
)
from aes import (
    _py_aes_ctr_encrypt as pure_ctr_encrypt,
)
from aes import (
    _py_aes_ecb_decrypt as pure_ecb_decrypt,
)
from aes import (
    _py_aes_ecb_encrypt as pure_ecb_encrypt,
)
from aes import (
    _py_aes_gcm_decrypt as pure_gcm_decrypt,
)
from aes import (
    _py_aes_gcm_encrypt as pure_gcm_encrypt,
)
from aes import (
    aes_cbc_decrypt as openssl_cbc_decrypt,
)
from aes import (
    aes_cbc_encrypt as openssl_cbc_encrypt,
)
from aes import (
    aes_ctr_encrypt as openssl_ctr_encrypt,
)
from aes import (
    aes_ecb_decrypt as openssl_ecb_decrypt,
)
from aes import (
    aes_ecb_encrypt as openssl_ecb_encrypt,
)
from aes import (
    aes_gcm_decrypt as openssl_gcm_decrypt,
)
from aes import (
    aes_gcm_encrypt as openssl_gcm_encrypt,
)

# ── Deterministic test data ──

KEY_128 = hashlib.sha256(b"benchmark-key-128").digest()[:16]
IV = hashlib.sha256(b"benchmark-iv").digest()[:16]
NONCE_12 = hashlib.sha256(b"benchmark-nonce-12").digest()[:12]
NONCE_16 = hashlib.sha256(b"benchmark-nonce-16").digest()[:16]

SMALL = b"Hello, World!"  # 13 bytes
MEDIUM = hashlib.sha256(b"medium-seed").digest() * 32  # 1 KB
LARGE = hashlib.sha256(b"large-seed").digest() * 2048  # 64 KB

# ── Pre-compute ciphertexts using zerodep's own encrypt ──

_ECB_SMALL_CT = pure_ecb_encrypt(SMALL, KEY_128)
_ECB_MEDIUM_CT = pure_ecb_encrypt(MEDIUM, KEY_128)
_ECB_LARGE_CT = pure_ecb_encrypt(LARGE, KEY_128)

_CBC_SMALL_CT = pure_cbc_encrypt(SMALL, KEY_128, IV)
_CBC_MEDIUM_CT = pure_cbc_encrypt(MEDIUM, KEY_128, IV)
_CBC_LARGE_CT = pure_cbc_encrypt(LARGE, KEY_128, IV)

_CTR_SMALL_CT = pure_ctr_encrypt(SMALL, KEY_128, NONCE_16)
_CTR_MEDIUM_CT = pure_ctr_encrypt(MEDIUM, KEY_128, NONCE_16)
_CTR_LARGE_CT = pure_ctr_encrypt(LARGE, KEY_128, NONCE_16)

_GCM_SMALL_CT, _GCM_SMALL_TAG = pure_gcm_encrypt(SMALL, KEY_128, NONCE_12)
_GCM_MEDIUM_CT, _GCM_MEDIUM_TAG = pure_gcm_encrypt(MEDIUM, KEY_128, NONCE_12)
_GCM_LARGE_CT, _GCM_LARGE_TAG = pure_gcm_encrypt(LARGE, KEY_128, NONCE_12)


# ── ECB encrypt ──


class TestEcbEncryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_encrypt, SMALL, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_encrypt, SMALL, KEY_128)


class TestEcbEncryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_encrypt, MEDIUM, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_encrypt, MEDIUM, KEY_128)


class TestEcbEncryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_encrypt, LARGE, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_encrypt, LARGE, KEY_128)


# ── ECB decrypt ──


class TestEcbDecryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_decrypt, _ECB_SMALL_CT, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_decrypt, _ECB_SMALL_CT, KEY_128)


class TestEcbDecryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_decrypt, _ECB_MEDIUM_CT, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_decrypt, _ECB_MEDIUM_CT, KEY_128)


class TestEcbDecryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_ecb_decrypt, _ECB_LARGE_CT, KEY_128)

    def test_openssl(self, benchmark):
        benchmark(openssl_ecb_decrypt, _ECB_LARGE_CT, KEY_128)


# ── CBC encrypt ──


class TestCbcEncryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_encrypt, SMALL, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_encrypt, SMALL, KEY_128, IV)


class TestCbcEncryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_encrypt, MEDIUM, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_encrypt, MEDIUM, KEY_128, IV)


class TestCbcEncryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_encrypt, LARGE, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_encrypt, LARGE, KEY_128, IV)


# ── CBC decrypt ──


class TestCbcDecryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_decrypt, _CBC_SMALL_CT, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_decrypt, _CBC_SMALL_CT, KEY_128, IV)


class TestCbcDecryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_decrypt, _CBC_MEDIUM_CT, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_decrypt, _CBC_MEDIUM_CT, KEY_128, IV)


class TestCbcDecryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_cbc_decrypt, _CBC_LARGE_CT, KEY_128, IV)

    def test_openssl(self, benchmark):
        benchmark(openssl_cbc_decrypt, _CBC_LARGE_CT, KEY_128, IV)


# ── CTR encrypt (symmetric — same function for encrypt/decrypt) ──


class TestCtrEncryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_ctr_encrypt, SMALL, KEY_128, NONCE_16)

    def test_openssl(self, benchmark):
        benchmark(openssl_ctr_encrypt, SMALL, KEY_128, NONCE_16)


class TestCtrEncryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_ctr_encrypt, MEDIUM, KEY_128, NONCE_16)

    def test_openssl(self, benchmark):
        benchmark(openssl_ctr_encrypt, MEDIUM, KEY_128, NONCE_16)


class TestCtrEncryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_ctr_encrypt, LARGE, KEY_128, NONCE_16)

    def test_openssl(self, benchmark):
        benchmark(openssl_ctr_encrypt, LARGE, KEY_128, NONCE_16)


# ── GCM encrypt ──


class TestGcmEncryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_encrypt, SMALL, KEY_128, NONCE_12)

    def test_openssl(self, benchmark):
        benchmark(openssl_gcm_encrypt, SMALL, KEY_128, NONCE_12)


class TestGcmEncryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_encrypt, MEDIUM, KEY_128, NONCE_12)

    def test_openssl(self, benchmark):
        benchmark(openssl_gcm_encrypt, MEDIUM, KEY_128, NONCE_12)


class TestGcmEncryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_encrypt, LARGE, KEY_128, NONCE_12)

    def test_openssl(self, benchmark):
        benchmark(openssl_gcm_encrypt, LARGE, KEY_128, NONCE_12)


# ── GCM decrypt ──


class TestGcmDecryptSmall:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_decrypt, _GCM_SMALL_CT, KEY_128, NONCE_12, _GCM_SMALL_TAG)

    def test_openssl(self, benchmark):
        benchmark(openssl_gcm_decrypt, _GCM_SMALL_CT, KEY_128, NONCE_12, _GCM_SMALL_TAG)


class TestGcmDecryptMedium:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_decrypt, _GCM_MEDIUM_CT, KEY_128, NONCE_12, _GCM_MEDIUM_TAG)

    def test_openssl(self, benchmark):
        benchmark(
            openssl_gcm_decrypt, _GCM_MEDIUM_CT, KEY_128, NONCE_12, _GCM_MEDIUM_TAG
        )


class TestGcmDecryptLarge:
    def test_pure_python(self, benchmark):
        benchmark(pure_gcm_decrypt, _GCM_LARGE_CT, KEY_128, NONCE_12, _GCM_LARGE_TAG)

    def test_openssl(self, benchmark):
        benchmark(openssl_gcm_decrypt, _GCM_LARGE_CT, KEY_128, NONCE_12, _GCM_LARGE_TAG)

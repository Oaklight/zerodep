"""Benchmark: zerodep PNG pure-Python paths (no Pillow)."""

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "png"))

from png import (
    Image,
    decode_bmp,
    decode_png,
    encode_bmp,
    encode_png,
    matrix_to_png,
    png_to_matrix,
)

# ============================================================================
# Helpers — generate test data once, reuse across benchmarks
# ============================================================================


def _make_pixels(mode, width, height, seed=42):
    rng = random.Random(seed)
    bpp = {"L": 1, "LA": 2, "RGB": 3, "RGBA": 4}[mode]
    return bytes(rng.randint(0, 255) for _ in range(width * height * bpp))


def _make_png_bytes_zerodep(mode, width, height, seed=42):
    """Generate PNG bytes using zerodep's own encoder."""
    pixels = _make_pixels(mode, width, height, seed)
    img = Image(width=width, height=height, data=pixels, mode=mode)
    return encode_png(img), pixels


def _make_bmp_bytes_zerodep(mode, width, height, seed=42):
    """Generate BMP bytes using zerodep's own encoder."""
    pixels = _make_pixels(mode, width, height, seed)
    img = Image(width=width, height=height, data=pixels, mode=mode)
    return encode_bmp(img), pixels


def _make_float_matrix(rows, cols, seed=42):
    rng = random.Random(seed)
    return [[rng.random() * 100 - 50 for _ in range(cols)] for _ in range(rows)]


# ============================================================================
# PNG Decode
# ============================================================================


class TestDecodeSmallRGBA:
    """Decode 64x64 RGBA PNG."""

    PNG, _ = _make_png_bytes_zerodep("RGBA", 64, 64)

    def test_zerodep(self, benchmark):
        benchmark(decode_png, self.PNG)


class TestDecodeMediumRGBA:
    """Decode 256x256 RGBA PNG."""

    PNG, _ = _make_png_bytes_zerodep("RGBA", 256, 256)

    def test_zerodep(self, benchmark):
        benchmark(decode_png, self.PNG)


class TestDecodeLargeRGBA:
    """Decode 1024x1024 RGBA PNG."""

    PNG, _ = _make_png_bytes_zerodep("RGBA", 1024, 1024)

    def test_zerodep(self, benchmark):
        benchmark(decode_png, self.PNG)


class TestDecodeMediumRGB:
    """Decode 256x256 RGB PNG."""

    PNG, _ = _make_png_bytes_zerodep("RGB", 256, 256)

    def test_zerodep(self, benchmark):
        benchmark(decode_png, self.PNG)


class TestDecodeMediumGray:
    """Decode 256x256 grayscale PNG."""

    PNG, _ = _make_png_bytes_zerodep("L", 256, 256)

    def test_zerodep(self, benchmark):
        benchmark(decode_png, self.PNG)


# ============================================================================
# PNG Encode
# ============================================================================


class TestEncodeSmallRGBA:
    """Encode 64x64 RGBA PNG."""

    PIXELS = _make_pixels("RGBA", 64, 64)
    IMG = Image(width=64, height=64, data=PIXELS, mode="RGBA")

    def test_zerodep(self, benchmark):
        benchmark(encode_png, self.IMG)


class TestEncodeMediumRGBA:
    """Encode 256x256 RGBA PNG."""

    PIXELS = _make_pixels("RGBA", 256, 256)
    IMG = Image(width=256, height=256, data=PIXELS, mode="RGBA")

    def test_zerodep(self, benchmark):
        benchmark(encode_png, self.IMG)


class TestEncodeLargeRGBA:
    """Encode 1024x1024 RGBA PNG."""

    PIXELS = _make_pixels("RGBA", 1024, 1024)
    IMG = Image(width=1024, height=1024, data=PIXELS, mode="RGBA")

    def test_zerodep(self, benchmark):
        benchmark(encode_png, self.IMG)


# ============================================================================
# BMP Decode / Encode
# ============================================================================


class TestDecodeBmpMediumRGB:
    """Decode 256x256 RGB BMP."""

    BMP, _ = _make_bmp_bytes_zerodep("RGB", 256, 256)

    def test_zerodep(self, benchmark):
        benchmark(decode_bmp, self.BMP)


class TestEncodeBmpMediumRGB:
    """Encode 256x256 RGB BMP."""

    PIXELS = _make_pixels("RGB", 256, 256)
    IMG = Image(width=256, height=256, data=PIXELS, mode="RGB")

    def test_zerodep(self, benchmark):
        benchmark(encode_bmp, self.IMG)


# ============================================================================
# Matrix round-trip
# ============================================================================


class TestMatrixRoundTrip:
    """Matrix -> PNG -> matrix round-trip, 256x256 float."""

    MATRIX = _make_float_matrix(256, 256)
    PNG = matrix_to_png(MATRIX)

    def test_zerodep_encode(self, benchmark):
        benchmark(matrix_to_png, self.MATRIX)

    def test_zerodep_decode(self, benchmark):
        benchmark(png_to_matrix, self.PNG)

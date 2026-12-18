#!/usr/bin/env python3
"""Self-test for tools/check.py and tools/build.py.

Usage:
  python3 tools/test_tools.py
"""
import copy
import importlib.util
import json
import pathlib
import struct
import tempfile
import time

TOOLS = pathlib.Path(__file__).resolve().parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


check = _load("check")
build = _load("build")


def make_png(w: int, h: int, extra: bytes = b"") -> bytes:
    def chunk(tag: bytes, payload: bytes) -> bytes:
        return struct.pack(">I", len(payload)) + tag + payload + b"\0\0\0\0"

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + extra + chunk(b"IDAT", b"")


def base_skin() -> tuple[dict, dict[str, bytes]]:
    manifest = {
        "schema": 1,
        "id": "demo",
        "version": 1,
        "name": "Demo",
        "author": "hilody",
        "license": "CC0-1.0",
        "description": "Minimal seek bar skin for testing.",
        "preview": {
            "seekbar": {
                "light": "preview/seekbar-light.webp",
                "dark": "preview/seekbar-dark.webp",
            }
        },
        "seekbar": {
            "track": {"kind": "flat"},
        },
    }
    # Minimal valid static WebP VP8L header (800 x 320): bits = (w-1) | ((h-1) << 14)
    pv = make_webp_vp8l(800, 320)
    files = {
        "skin.json": json.dumps(manifest).encode("utf-8"),
        "preview/seekbar-light.webp": pv,
        "preview/seekbar-dark.webp": pv,
    }
    return manifest, files


def make_webp_vp8l(w: int, h: int, pad: int = 0) -> bytes:
    bits = ((w - 1) & 0x3FFF) | (((h - 1) & 0x3FFF) << 14)
    body = b"\x2f" + struct.pack("<I", bits) + (b"\0" * (16 + pad))
    return b"RIFF" + struct.pack("<I", 4 + 8 + len(body)) + b"WEBPVP8L" + struct.pack("<I", len(body)) + body


def expect_problem(label: str, manifest: dict, files: dict[str, bytes], expected_substr: str) -> None:
    try:
        check.validate("demo", manifest, files, expected_part="seekbar")
    except check.Problem as e:
        assert expected_substr in str(e), f"{label}: got {e!r}, expected {expected_substr!r}"
        return
    raise AssertionError(f"{label}: expected failure containing {expected_substr!r}, but passed")


def test_checks() -> None:
    # 1. Valid baseline passes
    m, f = base_skin()
    parts = check.validate("demo", m, f, expected_part="seekbar")
    assert parts == ["seekbar"], f"unexpected parts: {parts}"

    # 2. Unknown top-level key fails
    m, f = base_skin()
    m["typo"] = 123
    expect_problem("unknown top key", m, f, "typo: unknown key")

    # 3. Unknown seekbar key fails
    m, f = base_skin()
    m["seekbar"]["feedback"] = True
    expect_problem("unknown seekbar key", m, f, "seekbar.feedback: unknown key")

    # 4. Thumb 36 fails (max 32 x 32)
    m, f = base_skin()
    m["seekbar"]["thumb"] = {"image": "assets/t.png", "size": [36, 20]}
    f["assets/t.png"] = make_png(36, 20)
    expect_problem("thumb 36", m, f, "seekbar.thumb.size")

    # 5. Thumb 32 passes
    m, f = base_skin()
    m["seekbar"]["thumb"] = {"image": "assets/t.png", "size": [32, 32]}
    f["assets/t.png"] = make_png(32, 32)
    check.validate("demo", m, f, expected_part="seekbar")

    # 6. Preview 801 px fails
    m, f = base_skin()
    f["preview/seekbar-light.webp"] = make_webp_vp8l(801, 320)
    expect_problem("preview 801 px", m, f, "801x320")

    # 7. Preview over 100 KiB fails
    m, f = base_skin()
    f["preview/seekbar-dark.webp"] = make_webp_vp8l(800, 320, pad=100 * 1024)
    expect_problem("preview > 100 KiB", m, f, "100 KiB")

    # 8. Version above 1_000_000 fails (audit 10-01)
    m, f = base_skin()
    m["version"] = 2_147_483_647
    expect_problem("version > 1_000_000", m, f, "version")

    # 9. Multiline description fails
    m, f = base_skin()
    m["description"] = "Line one\nLine two"
    expect_problem("multiline description", m, f, "single paragraph")

    # 10. Name > 40 chars fails
    m, f = base_skin()
    m["name"] = "x" * 41
    expect_problem("name > 40", m, f, "1..40")

    # 11. Manifest > 256 KiB fails
    m, f = base_skin()
    f["skin.json"] = b"{" + b" " * (256 * 1024) + b"}"
    expect_problem("manifest > 256 KiB", m, f, "256 KiB")

    # 12. Legacy plugin metadata key fails
    m, f = base_skin()
    m["metadata"] = {"apiVersion": 1}
    expect_problem("legacy metadata key", m, f, "metadata: unknown key")


def test_deterministic_build() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        skin_dir = root / "src" / "seekbar" / "demo"
        (skin_dir / "preview").mkdir(parents=True)
        (skin_dir / "assets").mkdir(parents=True)

        m, f = base_skin()
        m["seekbar"]["thumb"] = {"image": "assets/t.png", "size": [16, 16]}
        (skin_dir / "skin.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        (skin_dir / "preview" / "seekbar-light.webp").write_bytes(f["preview/seekbar-light.webp"])
        (skin_dir / "preview" / "seekbar-dark.webp").write_bytes(f["preview/seekbar-dark.webp"])
        (skin_dir / "assets" / "t.png").write_bytes(make_png(16, 16))

        build.build_all(root, quiet=True)
        zip1 = (root / "dist" / "demo" / "skin.zip").read_bytes()
        cat1 = (root / "skins.json").read_bytes()

        # Touch mtime and wait briefly, then rebuild: bytes must be identical.
        time.sleep(0.05)
        (skin_dir / "skin.json").touch()
        build.build_all(root, quiet=True)
        zip2 = (root / "dist" / "demo" / "skin.zip").read_bytes()
        cat2 = (root / "skins.json").read_bytes()

        assert zip1 == zip2, "building twice produced different skin.zip bytes"
        assert cat1 == cat2, "building twice produced different skins.json bytes"

        cat = json.loads(cat1.decode("utf-8"))
        assert cat["metadata"] == {"name": "Hilody", "author": "hilody"}
        assert cat["data"] == []
        assert len(cat["skins"]) == 1
        entry = cat["skins"][0]
        assert entry["id"] == "demo"
        assert entry["parts"] == ["seekbar"]
        assert entry["size"] == len(zip1)
        assert entry["preview"]["seekbar"]["light"] == "dist/demo/seekbar-light.webp"
        assert entry["preview"]["seekbar"]["dark"] == "dist/demo/seekbar-dark.webp"


def main() -> None:
    test_checks()
    test_deterministic_build()
    print("test_tools ok: all check assertions and deterministic build passed")


if __name__ == "__main__":
    main()

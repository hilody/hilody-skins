#!/usr/bin/env python3
"""Self-test for tools/check.py and tools/build.py.

Usage:
  python3 tools/test_tools.py
"""
import copy
import importlib.util
import io
import json
import pathlib
import struct
import subprocess
import sys
import tempfile
import time
import zipfile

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

    # 13. Single-string preview for both themes passes
    m, f = base_skin()
    pv = f["preview/seekbar-light.webp"]
    m["preview"]["seekbar"] = "preview/seekbar.webp"
    f = {"skin.json": json.dumps(m).encode("utf-8"), "preview/seekbar.webp": pv}
    parts = check.validate("demo", m, f, expected_part="seekbar")
    assert parts == ["seekbar"], f"unexpected parts for single preview: {parts}"

    # 14. Invalid preview type fails cleanly
    m, f = base_skin()
    m["preview"]["seekbar"] = 123
    expect_problem("preview wrong type", m, f, "preview.seekbar")

    # 15. Unhashable / wrong JSON types produce Problem, not TypeError traceback
    m, f = base_skin()
    m["seekbar"]["track"] = {"kind": []}
    expect_problem("kind list", m, f, "seekbar.track.kind")

    m, f = base_skin()
    m["seekbar"]["track"] = {"kind": "bars", "density": ["x"]}
    expect_problem("density list", m, f, "seekbar.track.density")

    m, f = base_skin()
    m["seekbar"]["track"] = []
    expect_problem("track list", m, f, "seekbar.track")

    m, f = base_skin()
    m["seekbar"] = []
    expect_problem("seekbar list", m, f, "seekbar")

    m, f = base_skin()
    m["preview"] = []
    expect_problem("preview list", m, f, "preview")

    # 16. Text length counts Unicode code points (40 emojis pass, 41 fail)
    m, f = base_skin()
    m["name"] = "🎵" * 40
    check.validate("demo", m, f, expected_part="seekbar")
    m["name"] = "🎵" * 41
    expect_problem("name 41 code points", m, f, "1..40")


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

        with zipfile.ZipFile(io.BytesIO(zip1)) as z:
            infos = z.infolist()
            names = [info.filename for info in infos]
            assert names, "skin.zip has no entries"
            assert names == sorted(names), f"skin.zip entries not sorted: {names}"
            for info in infos:
                assert info.date_time == (2026, 1, 1, 0, 0, 0), (
                    f"{info.filename} has date_time {info.date_time}, expected (2026, 1, 1, 0, 0, 0)"
                )

        # Touch mtime and wait briefly, then rebuild: bytes must be identical.
        time.sleep(0.05)
        (skin_dir / "skin.json").touch()
        build.build_all(root, quiet=True)
        zip2 = (root / "dist" / "demo" / "skin.zip").read_bytes()
        cat2 = (root / "skins.json").read_bytes()

        assert zip1 == zip2, "building twice produced different skin.zip bytes"
        assert cat1 == cat2, "building twice produced different skins.json bytes"

        cat = json.loads(cat1.decode("utf-8"))
        assert cat["metadata"] == {"name": "Hilody skins", "author": "hilody"}
        assert cat["data"] == []
        assert len(cat["skins"]) == 1
        entry = cat["skins"][0]
        assert entry["id"] == "demo"
        assert entry["parts"] == ["seekbar"]
        assert entry["size"] == len(zip1)
        assert entry["preview"]["seekbar"]["light"] == "dist/demo/seekbar-light.webp"
        assert entry["preview"]["seekbar"]["dark"] == "dist/demo/seekbar-dark.webp"


def test_single_preview_build() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        skin_dir = root / "src" / "seekbar" / "mono"
        (skin_dir / "preview").mkdir(parents=True)

        m, f = base_skin()
        m["id"] = "mono"
        m["preview"]["seekbar"] = "preview/seekbar.webp"
        (skin_dir / "skin.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        (skin_dir / "preview" / "seekbar.webp").write_bytes(f["preview/seekbar-light.webp"])

        cat = build.build_all(root, quiet=True)
        assert len(cat["skins"]) == 1
        entry = cat["skins"][0]
        assert entry["preview"]["seekbar"] == {
            "light": "dist/mono/seekbar.webp",
            "dark": "dist/mono/seekbar.webp",
        }
        assert (root / "dist" / "mono" / "seekbar.webp").is_file()
        assert not (root / "dist" / "mono" / "seekbar-light.webp").exists()
        assert not (root / "dist" / "mono" / "seekbar-dark.webp").exists()


def test_cli_wrong_type_no_traceback() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        skin_dir = root / "src" / "seekbar" / "demo"
        (skin_dir / "preview").mkdir(parents=True)

        m, f = base_skin()
        m["seekbar"]["track"] = {"kind": []}
        (skin_dir / "skin.json").write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        (skin_dir / "preview" / "seekbar-light.webp").write_bytes(f["preview/seekbar-light.webp"])
        (skin_dir / "preview" / "seekbar-dark.webp").write_bytes(f["preview/seekbar-dark.webp"])

        proc = subprocess.run(
            [sys.executable, str(TOOLS / "check.py"), str(root / "src")],
            capture_output=True,
            text=True,
        )
        assert proc.returncode != 0, "expected non-zero exit code for kind: []"
        assert "Traceback" not in proc.stderr and "Traceback" not in proc.stdout, (
            f"unexpected Python traceback:\n{proc.stderr}"
        )
        assert "seekbar.track.kind" in proc.stderr, f"expected clear error line, got: {proc.stderr!r}"


def _write_skin(root: pathlib.Path, skin_id: str, manifest: dict, files: dict[str, bytes]) -> None:
    skin_dir = root / "src" / "seekbar" / skin_id
    for rel, data in files.items():
        target = skin_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (skin_dir / "skin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def _write_stub_readmes(root: pathlib.Path) -> None:
    stub = (
        "# test\n\n"
        f"{build.GALLERY_START}\n"
        f"{build.GALLERY_END}\n"
    )
    (root / "README.md").write_text(stub, encoding="utf-8", newline="\n")
    (root / "README.vi.md").write_text(stub, encoding="utf-8", newline="\n")


def _expect_sync_error(label: str, root: pathlib.Path, expected_substr: str) -> None:
    try:
        build.check_readmes_in_sync(root)
    except ValueError as e:
        assert expected_substr in str(e), f"{label}: got {e!r}, expected {expected_substr!r}"
        return
    raise AssertionError(f"{label}: expected sync error containing {expected_substr!r}, but passed")


def test_repo_readmes_in_sync() -> None:
    build.check_readmes_in_sync(build.ROOT)


def test_readme_gallery_sync_and_drift() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        _write_stub_readmes(root)

        m1, f1 = base_skin()
        _write_skin(root, "demo", m1, f1)

        build.build_all(root, quiet=True)
        build.check_readmes_in_sync(root)

        en_readme = (root / "README.md").read_text(encoding="utf-8")
        vi_readme = (root / "README.vi.md").read_text(encoding="utf-8")
        assert "| Light | Dark | Skin | Description | Version | Download |" in en_readme
        assert "| Sáng | Tối | Skin | Mô tả | Phiên bản | Tải gói |" in vi_readme
        assert 'src="dist/demo/seekbar-light.webp"' in en_readme
        assert 'src="dist/demo/seekbar-dark.webp"' in en_readme
        assert f'width="{build.GALLERY_IMG_WIDTH}"' in en_readme
        assert "[skin.zip](dist/demo/skin.zip)" in en_readme
        assert "[skin.zip](dist/demo/skin.zip)" in vi_readme

        # Adding a skin without rebuilding must fail the sync check.
        m2, f2 = base_skin()
        m2["id"] = "extra"
        m2["name"] = "Extra"
        m2["description"] = "Second test skin."
        _write_skin(root, "extra", m2, f2)
        _expect_sync_error("added skin without rebuild", root, "out of sync")

        # Rebuilding restores sync.
        build.build_all(root, quiet=True)
        build.check_readmes_in_sync(root)

        # Drifting README gallery (e.g. stale README.md) must fail the sync check.
        drifted = (root / "README.md").read_text(encoding="utf-8").replace("Second test skin.", "Stale text.")
        (root / "README.md").write_text(drifted, encoding="utf-8", newline="\n")
        _expect_sync_error("stale README.md gallery", root, "README.md gallery is out of sync")

        # Deleting a referenced gallery preview image must fail the sync check.
        build.build_all(root, quiet=True)
        (root / "dist" / "extra" / "seekbar-dark.webp").unlink()
        _expect_sync_error("missing gallery image", root, "does not exist")

        # Rebuilding restores the image and passes again.
        build.build_all(root, quiet=True)
        build.check_readmes_in_sync(root)


def test_readme_gallery_single_preview_and_escaping() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        _write_stub_readmes(root)

        m, f = base_skin()
        pv = f["preview/seekbar-light.webp"]
        m["id"] = "mono"
        m["name"] = 'A | "B" <C>'
        m["description"] = "Desc | <tag>"
        m["preview"]["seekbar"] = "preview/seekbar.webp"
        files = {
            "skin.json": json.dumps(m).encode("utf-8"),
            "preview/seekbar.webp": pv,
        }
        _write_skin(root, "mono", m, files)

        build.build_all(root, quiet=True)
        build.check_readmes_in_sync(root)

        en_gallery = build.extract_gallery_block((root / "README.md").read_text(encoding="utf-8"))
        assert en_gallery.count('src="dist/mono/seekbar.webp"') == 2
        assert "**A &#124; \"B\" &lt;C&gt;**<br>`mono`" in en_gallery
        assert "Desc &#124; &lt;tag&gt;" in en_gallery
        assert 'alt="A &#124; &quot;B&quot; &lt;C&gt; (light)"' in en_gallery


def main() -> None:
    test_checks()
    test_deterministic_build()
    test_single_preview_build()
    test_cli_wrong_type_no_traceback()
    test_repo_readmes_in_sync()
    test_readme_gallery_sync_and_drift()
    test_readme_gallery_single_preview_and_escaping()
    print("test_tools ok: all check, deterministic build, and README gallery sync tests passed")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate all skins, build dist/<id>/skin.zip + previews, and write skins.json.

Usage:
  python3 tools/build.py
"""
import hashlib
import importlib.util
import io
import json
import pathlib
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG_META = {"name": "Hilody skins", "author": "hilody"}
FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)
MAX_CATALOG_SKINS = 500
MAX_CATALOG_BYTES = 1024 * 1024

_spec = importlib.util.spec_from_file_location(
    "check",
    pathlib.Path(__file__).resolve().parent / "check.py",
)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)


def zip_skin(skin_dir: pathlib.Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skin_dir.rglob("*")):
            if f.is_file():
                info = zipfile.ZipInfo(f.relative_to(skin_dir).as_posix(), FIXED_ZIP_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())
    return buf.getvalue()


def build_one(skin_dir: pathlib.Path, manifest: dict, parts: list[str], dist_dir: pathlib.Path) -> dict:
    skin_id = manifest["id"]
    out_dir = dist_dir / skin_id
    out_dir.mkdir(parents=True, exist_ok=True)

    zip_bytes = zip_skin(skin_dir)
    zip_path = out_dir / "skin.zip"
    zip_path.write_bytes(zip_bytes)

    expected_files = {"skin.zip"}
    preview_out: dict[str, dict[str, str]] = {}
    for part in parts:
        preview_out[part] = {}
        raw_pv = manifest["preview"][part]
        if isinstance(raw_pv, str):
            ext = pathlib.Path(raw_pv).suffix.lower()
            out_name = f"{part}{ext}"
            (out_dir / out_name).write_bytes((skin_dir / raw_pv).read_bytes())
            expected_files.add(out_name)
            rel_out = f"dist/{skin_id}/{out_name}"
            preview_out[part]["light"] = rel_out
            preview_out[part]["dark"] = rel_out
        else:
            for mode in ("light", "dark"):
                rel_src = raw_pv[mode]
                ext = pathlib.Path(rel_src).suffix.lower()
                out_name = f"{part}-{mode}{ext}"
                (out_dir / out_name).write_bytes((skin_dir / rel_src).read_bytes())
                expected_files.add(out_name)
                preview_out[part][mode] = f"dist/{skin_id}/{out_name}"

    for existing in sorted(out_dir.iterdir()):
        if existing.name not in expected_files:
            if existing.is_dir():
                shutil.rmtree(existing)
            else:
                existing.unlink()

    entry: dict = {
        "id": skin_id,
        "name": manifest["name"],
        "version": manifest["version"],
        "schema": manifest["schema"],
        "author": manifest["author"],
    }
    if "description" in manifest:
        entry["description"] = manifest["description"]
    entry["license"] = manifest["license"]
    entry["parts"] = parts
    entry["path"] = f"dist/{skin_id}/skin.zip"
    entry["size"] = len(zip_bytes)
    entry["sha256"] = hashlib.sha256(zip_bytes).hexdigest()
    entry["preview"] = preview_out
    return entry


def build_all(root: pathlib.Path = ROOT, quiet: bool = False) -> dict:
    src_dir = root / "src"
    dist_dir = root / "dist"
    validated = check.check_all(src_dir, quiet=quiet)
    if len(validated) > MAX_CATALOG_SKINS:
        raise SystemExit(f"Catalog has {len(validated)} skins (max {MAX_CATALOG_SKINS})")

    dist_dir.mkdir(parents=True, exist_ok=True)
    valid_ids = {m["id"] for _, m, _ in validated}
    for existing in sorted(dist_dir.iterdir()):
        if existing.name not in valid_ids:
            if existing.is_dir():
                shutil.rmtree(existing)
            else:
                existing.unlink()

    skins = [build_one(skin_dir, manifest, parts, dist_dir) for skin_dir, manifest, parts in validated]
    skins.sort(key=lambda s: s["id"])

    catalog = {
        "metadata": CATALOG_META,
        "data": [],
        "skins": skins,
    }
    catalog_bytes = (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if len(catalog_bytes) > MAX_CATALOG_BYTES:
        raise SystemExit(f"skins.json is {len(catalog_bytes)} bytes (max {MAX_CATALOG_BYTES})")
    (root / "skins.json").write_bytes(catalog_bytes)
    if not quiet:
        print(f"{len(skins)} skin(s) built -> skins.json ({len(catalog_bytes)} bytes)")
    return catalog


def main() -> None:
    build_all(ROOT)


if __name__ == "__main__":
    main()

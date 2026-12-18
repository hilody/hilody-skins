# Changelog

All notable changes to `hilody-skins` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Imported all 28 seek bar skins from `hilody-plugins` into `src/seekbar/<id>/` using the `skin.json` schema v1 format (preserving plugin version numbers for migration order).
- Added light and dark 800 × 320 WebP interim previews for all 28 seek bar skins (24 copied from mockups, 4 `*-strands` skins captured from the mockup renderer).
- Added validation, build, import, and self-test tooling (`tools/check.py`, `tools/lottie_rules.py`, `tools/build.py`, `tools/import_from_plugins.py`, `tools/test_tools.py`).
- Generated deterministic `dist/<id>/skin.zip` packages, extracted previews, and the root `skins.json` catalog.
- Added English (`README.md`) and Vietnamese (`README.vi.md`) documentation covering the skin format, every `seekbar` key, preview rules, and build commands.

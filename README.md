<p align="right">
  <strong>English</strong> · <a href="README.vi.md">Tiếng Việt</a>
</p>

# hilody-skins

Official skin repository for [Hilody](https://github.com/hilody/hilody).

## What is a Skin?

A Hilody skin is a **data-only** visual package (`skin.json` + static images and/or Lottie JSON). Skins carry **no executable code**, make **no network requests**, and require **no permission prompts**.

Seek bar skins (`seekbar`) are supported first; cover and full-app skins will be added in future schema updates alongside `seekbar`.

## Installation

> **Work in progress**: **Skin Store** and manual `.zip` skin installation are not in the current Hilody release yet; they come with the next Hilody version.

Once available in Hilody:

1. Hilody will ship with this repository built into **Skin Store** (shared repository list with Plugins).
2. To add it manually, paste the catalog URL:
   ```
   https://raw.githubusercontent.com/hilody/hilody-skins/main/skins.json
   ```
3. You will also be able to install any packaged `.zip` file manually from [`dist/`](./dist/).

## Available Seek Bar Skins (28)

<details>
<summary>View all 28 seek bar skins</summary>

| ID | Name | Version | Style |
| :--- | :--- | :---: | :--- |
| `aurora` | Cực quang | 2 | Mirrored wave with teal-to-purple glow |
| `aurora-strands` | Dải cực quang | 1 | Four glowing teal-to-purple strands pulsing with the music |
| `autumn` | Mùa thu lá bay | 3 | Warm autumn colors with drifting maple leaves |
| `bubble` | Bọt khí | 3 | Jade dots with rising bubbles |
| `car` | Xe dạo phố | 4 | Classic car cruising along a thin track |
| `cassette` | Băng cát-xét | 3 | Retro cassette tape with spinning reels |
| `cat` | Mèo đi dạo | 3 | Walking cat that curls up to sleep when paused |
| `coffee` | Tách cà phê | 3 | Steaming coffee cup gliding across the bar |
| `firefly` | Đom đóm | 3 | Glowing dots with floating fireflies |
| `firefly-strands` | Dải đom đóm | 1 | Two warm golden strands converging with rising fireflies |
| `fish` | Cá bơi | 3 | Swimming fish riding a gentle wave |
| `flame` | Ngọn lửa | 3 | Height-colored fire bars with rising sparks |
| `ghost` | Bóng ma nhỏ | 3 | Cute floating ghost on a wavy track |
| `heartbeat` | Nhịp tim | 3 | Rhythmic wave with floating hearts |
| `matrix` | Ma trận xanh | 3 | Cyberpunk neon-green bars with rising code blocks |
| `nebula-strands` | Tinh vân | 2 | Four per-strand colored waves converging through a glowing star |
| `neon` | Neon | 2 | Pure declarative pink-to-blue glowing bars |
| `notes` | Nốt nhạc | 3 | Music-reactive wave emitting musical notes |
| `ocean` | Sóng biển | 2 | Deep-blue ocean wave with sea spray particles |
| `rainbow` | Cầu vồng | 2 | Multicolor mirrored wave with neon glow |
| `rocket` | Tàu vũ trụ | 6 | Spaceship flying across the wave with thruster flames |
| `runner` | Người chạy | 3 | Stick figure running along a thin track |
| `sakura` | Hoa anh đào | 3 | Soft pink wave with falling cherry blossom petals |
| `sakura-strands` | Dải anh đào | 2 | Three soft-pink silk strands converging with falling petals |
| `snail` | Ốc sên | 3 | Crawling snail with a fixed-color trail |
| `starfall` | Mưa sao băng | 4 | Golden wave with sparkling falling stars |
| `sunset` | Hoàng hôn | 2 | Red-to-gold sunset hills with warm glow |
| `vinyl` | Đĩa than | 2 | Spinning Lottie vinyl record tinted to your theme |

</details>

## Folder Layout

Each skin source lives under `src/<part>/<id>/` and builds into `dist/<id>/` plus the root [`skins.json`](./skins.json) catalog:

```text
src/seekbar/<id>/
├── skin.json                    # manifest (required, ≤ 256 KiB / 262,144 bytes)
├── preview/
│   ├── seekbar-light.webp       # 800 × 320 px, ≤ 100 KiB / 102,400 bytes
│   └── seekbar-dark.webp        # (or a single preview image shared by both themes)
└── assets/                      # optional: PNG/WebP sprites or Lottie JSON

dist/<id>/
├── skin.zip                     # deterministic zip containing skin.json, preview/, assets/
├── seekbar-light.webp           # extracted for store listing without downloading the zip
└── seekbar-dark.webp            # (single-preview skins extract one seekbar.<ext> file)
```

## `skin.json` Format

Example:

```json
{
  "schema": 1,
  "id": "neon",
  "version": 2,
  "name": "Neon",
  "author": "hilody",
  "license": "CC0-1.0",
  "description": "Thick glowing bars transitioning from pink to blue.",
  "preview": {
    "seekbar": {
      "light": "preview/seekbar-light.webp",
      "dark": "preview/seekbar-dark.webp"
    }
  },
  "seekbar": {
    "track": { "kind": "bars", "density": "loose", "color": "grad", "rest": "outline" },
    "colors": { "primary": "#ff4fd8", "secondary": "#4fd8ff" },
    "glow": 8
  }
}
```

### Top-Level Keys

| Key | Required | Rules |
| :--- | :---: | :--- |
| `schema` | Yes | Must be `1`. |
| `id` | Yes | `^[a-z0-9][a-z0-9_-]{0,63}$`, must match folder name and be unique across the repo. |
| `version` | Yes | Integer `1..1,000,000` (monotonically incremented on updates). |
| `name` | Yes | Single-paragraph text, `1..40` Unicode code points (no line breaks, control chars, or repeated spaces). |
| `author` | Yes | Single-paragraph text, `1..40` Unicode code points. |
| `license` | Yes | Single-paragraph text, `1..64` Unicode code points (e.g. `CC0-1.0`). |
| `description` | No | Single-paragraph text, `0..200` Unicode code points. |
| `preview` | Yes | Object mapping each skin part (`seekbar`) to `{ "light": "...", "dark": "..." }` or a single path string used for both themes. |
| `seekbar` | Yes* | Declarative seek bar definition (*required for seek bar skins). |

> **Text length units**: Lengths for `name`, `author`, `license`, and `description` are counted in **Unicode code points** (matching Python `len()` and Dart `runes.length`).
>
> **Unknown keys**: The Hilody app ignores unknown keys so skins written for newer versions still open on older app builds. In this repository, `tools/check.py` **treats unknown keys as errors** to catch typos before publishing.

### `seekbar` Block Schema

Colors (`SkinColor`) accept a theme role (`primary`, `secondary`, `tertiary`, `onSurface`, `onSurfaceVariant`) or a 6-digit hex color `#rrggbb` (no alpha).

#### Top-level `seekbar` keys

| Key | Required | Rules & Defaults |
| :--- | :---: | :--- |
| `track` | Yes | Track geometry and style (see below). |
| `colors` | No | `{ "primary"?: SkinColor, "secondary"?: SkinColor }` (omitted follows active theme). |
| `baseline` | No | Number `0.2..0.9` (default `0.5`), vertical anchor fraction inside the 72 dp seek bar band. |
| `glow` | No | Number `0..16` (default `0`), glow radius. |
| `thumb` | No | Custom sprite strip or Lottie animation riding at the playhead. |
| `emitter` | No | Particle emitter spawning images from the playhead while playing. |

#### `seekbar.track`

Requires `kind`. Only keys belonging to the chosen `kind` are permitted:

| `kind` | Allowed keys & values |
| :--- | :--- |
| `bars`, `dots`, `line`, `mirror` | `density`: `loose` \| `mid` *(default)* \| `dense`; `color`: `solid` *(default)* \| `grad` \| `height`; `rest`: `dim` *(default)* \| `outline` \| `hide` |
| `squig` | `amplitude`: `low` \| `mid` *(default)* \| `high`; `wavelength`: `short` \| `mid` *(default)* \| `long`; `motion`: `drift` *(default)* \| `music` \| `still`; `thumb`: `bar` *(default)* \| `dot` \| `none` |
| `strands` | `count`: integer `2..4` *(default `4`)*; `amplitude`: `low` \| `mid` *(default)* \| `high`; `motion`: `drift` \| `music` *(default)* \| `still`; `thumb`: `bar` *(default)* \| `dot` \| `none`; `color`: `solid` *(default)* \| `grad` \| `perStrand`; `pinch`: boolean *(default `false`)* |
| `flat` | `thickness`: `thin` \| `mid` *(default)* \| `thick`; `stroke`: `solid` *(default)* \| `dots` \| `dashes`; `thumb`: `bar` *(default)* \| `dot` \| `none`; `color`: `solid` *(default)* \| `grad` |

#### `seekbar.thumb`

Specify **exactly one** of `image` (sprite strip) or `lottie` (Lottie JSON):

- **Common keys**:
  - `size` *(required)*: `[width, height]` in dp, each `4..32` (thumbs are capped at `32 × 32` dp so they always fit inside the seek bar bleed margin).
  - `anchor`: `[x, y]`, each `0..1` (default `[0.5, 0.5]`).
- **Sprite (`image`)**:
  - `image` *(required)*: `assets/<name>.png` or `.webp` (`[A-Za-z0-9_.-]{1,64}`).
  - `frames`: integer `1..64` (default `1`); image pixel width must be divisible by `frames`.
  - `fps`: integer `1..30` (default `12`).
  - `tint`: `SkinColor`.
  - `paused`: integer `0..frames-1` (default `0`).
- **Lottie (`lottie`)**:
  - `lottie` *(required)*: `assets/<name>.json` (≤ 256 KiB; validated against the strict safe-subset whitelist in `tools/lottie_rules.py`: shape/null layers only, 1–20 layers, ≤ 300 frames, `fr` 1–60, canvas 1–1024, no expressions, mattes, effects, slots, or dashed strokes).
  - `recolor`: `{ "<groupName>": SkinColor }` (max 8 group names, each matching a shape group `nm` in the Lottie file).
  - `paused`: frame index (`0 <= paused < op - ip`) or `"freeze"` (default `0`).

#### `seekbar.emitter`

| Key | Required | Rules |
| :--- | :---: | :--- |
| `image` | Yes | `assets/<name>.png` or `.webp`. |
| `size` | Yes | `[width, height]` in dp: width `4..64`, height `4..72`. |
| `rate` | Yes | Number `0 < rate <= 20` particles per second. |
| `life` | Yes | `[min, max]` seconds with `0 < min <= max <= 3`. |
| `velocity` | Yes | `{ "x": [min, max], "y": [min, max] }` in px/s, each `-200..200` with `min <= max`. |
| `anchor` | No | `[x, y]`, each `0..1`. |
| `tint` | No | `SkinColor`. |
| `spin` | No | `[min, max]` deg/s within `-720..720` (`min <= max`). |
| `fade` | No | Boolean (`true` or `false`). |

#### Package & Asset Limits

All file-size limits use **binary units** (KiB = 1,024 bytes, MiB = 1,048,576 bytes):

- `skin.json`: ≤ 256 KiB (`262,144` bytes), valid UTF-8 JSON without duplicate keys.
- Total unpacked size ≤ 1 MiB (`1,048,576` bytes); compressed `skin.zip` ≤ 1 MiB (`1,048,576` bytes).
- Asset images (`assets/*.png|webp`): static PNG or WebP (extension must match file header; no APNG or animated WebP), ≤ 512 KiB (`524,288` bytes), each side `1..2048` px.
- No `.js` files and no unreferenced files inside the skin folder.
- Full rendering and runtime specification: [`docs/plugin-host-api.md#seekbar-plugins`](https://github.com/hilody/hilody/blob/dev/docs/plugin-host-api.md#seekbar-plugins) in the main Hilody repository (`dev` branch).

## Preview Rules

- Under `preview.seekbar`, provide either both theme variants (`{ "light": "preview/seekbar-light.webp", "dark": "preview/seekbar-dark.webp" }`) or a **single path string** (e.g. `"preview/seekbar.webp"`) when the skin has one color variant for both themes.
- Format: static WebP or PNG (extension must match header; no animated images).
- Dimensions: **exactly `800 × 320` px** for `seekbar` (and never exceeding 2048 px on any side).
- File size: **≤ 100 KiB (`102,400` bytes)** each (binary KiB).
- Previews are stored inside `skin.zip` (for offline display in Installed Skins) and extracted to `dist/<id>/` (for Store listings without downloading packages). For single-string previews, `tools/build.py` extracts one file (`dist/<id>/seekbar.<ext>`) and sets both `light` and `dark` in `skins.json` to that file so the app always reads one catalog shape.

## Known Gaps

- **Interim previews**: The current seek bar preview images were captured from the web mockup renderer and will be redrawn using the Hilody app's own renderer once it ships. In particular, the 3 `*-strands` skins with particle emitters (`firefly-strands`, `nebula-strands`, `sakura-strands`) currently show no particles in their interim previews.
- **Hostile rule test suite**: `tools/test_tools.py` currently covers core schema, preview, type-safety, and deterministic-build checks. Porting the full hostile seekbar rule tests and Lottie fixture/limit suites from `hilody-plugins` is planned as a follow-up.

## Check, Build & Test

Requires Python 3.10+ (standard library only):

```bash
python3 tools/check.py        # validate all skins under src/*/<id>/
python3 tools/build.py        # run checks, build dist/<id>/skin.zip + previews, write skins.json
python3 tools/test_tools.py   # run checker and deterministic build self-tests
```

The one-off migration converter kept for reference (idempotent, re-runnable):

```bash
python3 tools/import_from_plugins.py /path/to/hilody-plugins
```

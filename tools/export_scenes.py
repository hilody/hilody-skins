#!/usr/bin/env python3
"""Export the pictures of the scene skins from their JavaScript drawings.

Writes src/seekbar/<id>/assets/{rest,played,thumb}.webp at three times the drawn
size (lossless WebP, no metadata, so a rerun gives the same bytes on the same
tool versions) and prints the thumb numbers that skin.json must declare.

Needs `node`, `rsvg-convert` (librsvg) and `magick` (ImageMagick) on PATH:

  nix shell 'nixpkgs#nodejs' 'nixpkgs#librsvg' 'nixpkgs#imagemagick' -c python3 -I tools/export_scenes.py /path/to/mockups

The mockups folder holds _seekbar-scene.js and _seekbar-scene-art.js. They are
run as code by node: point this only at a checkout you trust.
"""
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCALE = 3
BAND = 72
SKINS = ("lantern", "garden", "lotus", "hanoi", "glass")
# Thumbs whose drawing spills out of its own viewBox (the mockup lets it show):
# export this wider box instead, or the edge is cut off.
THUMB_VIEW = {"garden": (0, 0, 33, 24.2), "hanoi": (-0.4, 0, 32.8, 29.9)}

# Loads both drawing files with the little of a browser they touch at load time.
JS = r"""
const fs=require("fs");
const [dir,ids]=[process.argv[1],JSON.parse(process.argv[2])];
const src=["_seekbar-scene-art.js","_seekbar-scene.js"].map(f=>fs.readFileSync(dir+"/"+f,"utf8"));
const SCN=new Function("location",src.join("\n")+";return SCN")({search:""});
console.log(JSON.stringify(Object.fromEntries(ids.map(id=>{
  const s=SCN.LIST[id];
  return [id,{w:s.w,base:s.base??62,thumb:s.thumb,thumbSvg:SCN[s.thumb.s],rest:SCN[id](false),played:SCN[id](true)}];
}))));
"""


def read_drawings(mockups: pathlib.Path) -> dict:
    out = subprocess.run(
        ["node", "-e", JS, "--", str(mockups.resolve()), json.dumps(SKINS)],
        check=True, capture_output=True, text=True,
    )
    return json.loads(out.stdout)


def rasterize(svg: str, width: int, height: int, out: pathlib.Path, black: bool = False) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "a.svg"
        png = pathlib.Path(tmp) / "a.png"
        src.write_text(svg, encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", str(width), "-h", str(height), "-o", str(png), str(src)],
            check=True,
        )
        # The app tints `rest` and keeps only its alpha, so drop its colours.
        tint = ["-channel", "RGB", "-evaluate", "set", "0", "+channel"] if black else []
        subprocess.run(
            ["magick", str(png), *tint, "-strip", "-define", "webp:lossless=true",
             "-define", "webp:method=6", str(out)],
            check=True,
        )


def thumb_svg(svg: str, view: tuple) -> str:
    """The thumb drawing as a standalone file showing [view]."""
    start = svg.index('viewBox="')
    end = svg.index('"', start + len('viewBox="')) + 1
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" '
        f'viewBox="{" ".join(map(str, view))}"' + svg[end:]
    )


def export(skin_id: str, d: dict, out_dir: pathlib.Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ("rest", "played"):
        rasterize(d[name], d["w"] * SCALE, BAND * SCALE, out_dir / f"{name}.webp", black=name == "rest")

    t = d["thumb"]
    drawn = d["thumbSvg"].split('viewBox="0 0 ')[1].split('"')[0]
    vw, vh = map(float, drawn.split())
    x, y, w, h = THUMB_VIEW.get(skin_id, (0, 0, vw, vh))
    # The mockup draws the viewBox into thumb.w x thumb.h; a wider box keeps
    # that scale, shrunk only as far as the app's 32 dp limit asks.
    scale = min(t["w"] / vw, 32 / w, 32 / h)
    size = [round(w * scale, 1), round(h * scale, 1)]
    rasterize(
        thumb_svg(d["thumbSvg"], (x, y, w, h)),
        round(size[0] * SCALE), round(size[1] * SCALE), out_dir / "thumb.webp",
    )
    anchor = [
        (t["ax"] * vw - x) / w,
        ((d["base"] - t["y"]) / t["h"] * vh - y) / h,
    ]
    return {
        "tileWidth": d["w"],
        "baseline": round(d["base"] / BAND, 2),
        "size": [int(v) if v == int(v) else v for v in size],
        "anchor": [round(v, 2) for v in anchor],
    }


def main(argv: list) -> None:
    if len(argv) != 1:
        raise SystemExit(__doc__)
    for skin_id, d in read_drawings(pathlib.Path(argv[0])).items():
        print(skin_id, json.dumps(export(skin_id, d, ROOT / "src" / "seekbar" / skin_id / "assets")))


if __name__ == "__main__":
    main(sys.argv[1:])

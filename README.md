# Banana-split keyboard

My first split keyboard: 18 Choc keys per half (5×3 + 3 thumbs), wireless with a nice!nano v2.

![preview](docs/preview.png)

## What's in this repo

| Path | What it is |
|------|-----------|
| `ergogen/config.yaml` | **The design.** Key layout, board shape, and which parts go where. Commented line by line. |
| `ergogen/footprints/ceoloide/` | Part shapes (sockets, diodes, nice!nano…) from [ceoloide/ergogen-footprints](https://github.com/ceoloide/ergogen-footprints), linked as a git submodule. |
| `ergogen/footprints/banana/` | Our own part shapes, e.g. the side-pushed reset button. |
| `.github/workflows/build.yml` | Makes GitHub build the PCB file for you on every push. |
| `tools/render_preview.py` | Draws the preview picture from the PCB file. |
| `docs/DESIGN_NOTES.md` | Wiring table and things to check before ordering. |
| `docs/PARTS.md` | **Parts list** for both halves: what you have picked and what is still missing. |
| `yaml.file`, `school-written-yaml`, `codex_made_use_for_INSPIRATION` | Earlier drafts, kept for reference. |

## Getting the PCB file (no install needed)

1. Change `ergogen/config.yaml` (you can even edit it on github.com) and commit.
2. Open the **Actions** tab, then click the newest **Build keyboard** run.
3. Download **banana-split-build** at the bottom. It contains:
   - `pcbs/banana_split.kicad_pcb`: open it in KiCad 8 to wire it up
   - `outlines/*.dxf`: the board shape
   - `preview.png`: a quick picture to check

## Building on your own computer (optional)

You need [Node.js](https://nodejs.org) and git.

```sh
git clone --recurse-submodules https://github.com/Ponjiru877/banan-split-keyboard-v1
cd banan-split-keyboard-v1
npx ergogen ergogen -o output
```

If you already cloned without `--recurse-submodules`, run `git submodule update --init` once.

## Plan

1. Design in Ergogen ← *we are here*
2. Wire (route) the PCB in KiCad and order it
3. Solder
4. Flash ZMK firmware

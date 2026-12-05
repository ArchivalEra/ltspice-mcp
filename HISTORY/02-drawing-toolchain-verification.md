# 02 · Circuit Drawing & EDA Toolchain Verification (`2026-12-05`)

> Empirical comparison of four diagram/EDA stacks tested under `/mnt/hdd/eda-verify` (`sda1`) against `deliverables/figures-src/` QA gates (`whiten.py`, `check_svg_fig.py`, `collide3.py`).

## Disk Placement Rule

- Large toolchains, virtualenvs, npm prefixes, and package caches must live on `sda1` (`/mnt/hdd/`, e.g. `/mnt/hdd/figvenv`, `/mnt/hdd/eda-verify`, `/mnt/hdd/t3code-projects/.venv-ltspice-mcp`), never in SSD scratch directories under `~/.t3` or `~/.cache`.

## Verified Findings by Stack

1. **Typst (`0.15.2`) + `zap` (`0.6.0`) / `circuiteria` (`0.2.1`) -> PDF -> `dvisvgm`**
   - Typst's native `format="svg"` converts text to `<symbol>` + `<use>` (`text=0, use=11`), which fails `check_svg_fig.py`.
   - Compiling Typst to PDF first and converting via `dvisvgm --pdf --exact --font-format=woff2` (~0.13–0.7 s total) preserves real `<text>` DOM nodes and CJK characters (`use=0`) and passes both `whiten.py` and `check_svg_fig.py`.
   - **Decision**: Primary concise replacement for hand-written `circuitikz` on analog/power schematics (`zap`) and simple gate diagrams (`circuiteria`).

2. **`Digital` (`v0.31`, H. Neemann) + OpenJDK `25.0.5.1`**
   - Ships built-in `lib/DIL Chips/74xx/` models for all required lab ICs (`7400`, `7402`, `7403`, `7420`, `7490`, `74125`, `74138`, `74161`) with authentic DIL pin numbers.
   - `java -cp Digital.jar CLI test` verifies truth tables and counter sequences before export; `CLI svg -ieee -highContrast -monochrome -hideTest` produces `<text> > 0, use == 0` SVGs that pass `whiten.py` and `check_svg_fig.py` unmodified.
   - **Decision**: Best fit for digital-electronics IC wiring diagrams (Labs 1–3).

3. **Native `yosys` (`0.66`) + `netlistsvg` (`1.0.2`) + `wavedrom-cli` (`3.2.0`)**
   - `yosys` + `netlistsvg` auto-routes gate-level Verilog with zero coordinate math, but omits SVG `viewBox` and cannot render DIL IC pinout diagrams.
   - `wavedrom-cli` produces textbook digital timing waveforms from JSON, but emits `<use>` elements for clock markers (`use > 0`), requiring flattening or exemption if fed to `check_svg_fig.py`.

4. **`SKiDL` (`3.0.0`) / `atopile` (`0.12.6`) + `KiCad` (`10.0.8`)**
   - `kicad-cli sch export svg -b -e --draw-hop-over -n` exports clean `<text>` SVGs (`use=0`) passing `check_svg_fig.py`.
   - `SKiDL` reads `/usr/share/kicad/symbols/` (`Device`, `74xx`) cleanly for netlists, but `generate_schematic()` auto-layout leaves full A4 margins and overlapping component/pin labels; `atopile 0.12.6` reports that its classic CLI is unsupported (`0.16+` moved to app).
   - **Decision**: Keep for hardware netlists/KiCad workflows, not automatic textbook diagram generation.

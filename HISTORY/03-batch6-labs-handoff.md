# 03 · `batch6-labs` Handoff & Open SPICE Model Assumptions

> Notes from the `2026-12-05` handoff from main repo `S26-1_202609` (replacing retired `multisim-mcp`) covering 9 lab reports (6 Electronics + 3 Electrical Machinery), awaiting user confirmation before starting deliverables in `deliverables/figures-batch6-labs/`.

## Role Split

- **Real physical/analog simulation**: Remains strictly `ltspice-mcp` driving Linux-native `ngspice` (`matplotlib` with `Noto Sans CJK SC` + opaque white background for curves/waveforms, checked by `collide3.py --all` and `whiten.py`).
- **Schematics**: `Digital CLI` for verified 74LS IC wiring (Electronics Labs 1–3) and `Typst + zap -> dvisvgm` (or `circuitikz` where needed) for analog/power schematics, all verified by `check_svg_fig.py` + `whiten.py`.

## Device Models & Prerequisite Parameters to Confirm

This repository contains test fixtures under `tests/fixtures/` only — no vendor `.lib`/`.sub` libraries for discrete 74LS/op-amp/BJT parts. Before running the `batch6-labs` simulations, confirm whether textbook/generic SPICE models should be constructed for:

1. **Electronics Lab 1 (`74LS20` 14-point VTC)**: Transistor-level TTL `74LS20` equivalent deck (XSPICE digital gates cannot capture analog multi-emitter/totem-pole $V_{OH}, V_{OL}, V_{\text{off}}, V_{\text{on}}, V_T$).
2. **Electronics Lab 4 (`HKSLSDXY-V0.2` CE amplifier)**: Specific NPN BJT model (`2N2222A` / `9013` / `2N3904`) calibrated to preview $\beta = 100$.
3. **Electronics Labs 5–6 (`μA741`, `LM339`)**: Macromodels capturing `±10.5~11 V` output saturation vs. ideal `±12 V` dual-baseline comparisons and OC pull-up edges.
4. **Electrical Machinery Labs 1–3 (`DJ11`, `DJ16`)**: Whether reference equivalent impedances ($R_1, X_1, R_2', X_2', R_m, X_m$ and 50 Hz per-phase $Z_\phi$) should use representative values for ratio/topology checks (with measured hysteresis tables left blank for lab entry).

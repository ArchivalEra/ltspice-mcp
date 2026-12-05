# 01 · Fork Provenance, Einfacht Upgrade, and Linux `ngspice` Baseline

> Provenance narrative for this `ltspice-mcp` fork, its branch layout (`master` tracking `upstream/master` only, `dev` for Einfacht and local tooling), and the Linux `ngspice` simulation baseline.

## Fork Branch Layout & Suite Upgrade

- Upstream `https://github.com/cognitohazard/ltspice-mcp.git` is kept fetch-only (`push` disabled, refspec restricted to `+refs/heads/master:refs/remotes/upstream/master`) with `GPL-3.0-or-later` licensing and attribution intact.
- Local `master` mirrors `upstream/master` (`cdcb71d7`) with zero local commits; Einfacht governance (`zreflect/`, `knobs.json`, `ANCHORS.json`, `FACTS.json`, `STATE.md`, `PRINCIPLES.md`, `HISTORY/`) and fork development live exclusively on the `dev` branch and must never be sent in upstream PRs.
- On `2026-12-05`, the Einfacht suite on `dev` was upgraded via `trust.py --upgrade` from `suite_seq=24` to `suite_seq=33` against `/mnt/hdd/zcode-projects/Einfacht`, switching narrative history from root `HISTORY.md` to folder mode (`REFLECT_HISTORY_MODE=folder`), and `98` stale `remotes/upstream/*` branches were pruned.
- Course diagramming and lab-report deliverables (`batch6-labs`) were handed off on `2026-12-05` to the dedicated `GeneralElectric` repo; this fork focuses on tracking upstream `ltspice-mcp` and advising on Linux `ngspice` simulation.

## Pure Linux `ngspice` vs. LTspice / Multisim

- `ltspice-mcp.toml` pins `default = "ngspice"` and `ngbehavior = "hsa"`. The host runs Debian `ngspice 47+ds-1` (`/usr/bin/ngspice`) with XSPICE codemodels (`analog.cm`, `digital.cm`, `spice2poly.cm`, `table.cm`, `tlines.cm`, `xtradev.cm`, `xtraevt.cm`) and zero Wine dependencies.
- `ltspice-mcp` passes `-n` (`NGSPICE_NO_USER_INIT`) so user `.spiceinit` files cannot silently alter `ngbehavior`.
- **Boundary**: Pure Linux `ngspice` replaces Multisim/LTspice for netlist-driven SPICE analysis (`.op`, `.dc`, `.ac`, `.tran`, `.meas`, raw waveform extraction, and automated batch sweeps). It does **not** provide Multisim's interactive GUI schematic editor or virtual oscilloscope/ELVIS hardware panels, nor LTspice `.asc`/`.asy` editing when LTspice symbol libraries are absent.
- Verification baseline on `2026-12-05`: `tests/test_ngspice_*.py` and `tests/test_ngbehavior.py` ran `333 passed, 1 skipped, 1 xfailed`.

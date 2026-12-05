# AGENTS.md

Routing and project-specific rules for this `ltspice-mcp` fork (`dev` development branch off clean upstream `master`, `GPL-3.0-or-later`).
Core engineering specs for the simulator server live in [CLAUDE.md](CLAUDE.md), [docs/DESIGN.md](docs/DESIGN.md), [docs/USAGE.md](docs/USAGE.md), and [docs/TESTING.md](docs/TESTING.md).

## Truth Sources & Gates

- **Principles**: [PRINCIPLES.md](PRINCIPLES.md) (rendered from `zreflect/doc.py` + `reflect-local/principles.json`).
- **Live state & ledger**: [STATE.md](STATE.md) & `FACTS.json` (reconciled via `zreflect/facts.py`).
- **Verification**:

```bash
python3 zreflect/registry.py --run commit
python3 zreflect/registry.py --run start-of-work
python3 zreflect/harness.py
# Keep uv's virtualenv outside the repo so FACTS.json and check_secrets.py never scan site-packages:
export UV_PROJECT_ENVIRONMENT=/mnt/hdd/t3code-projects/.venv-ltspice-mcp
uv run ruff check --config pyproject.toml src/ tests/
uv run pyright --pythonplatform Linux
```

## Fork Scope & License

- Keep `GPL-3.0-or-later` licensing and upstream attribution intact (`upstream` = `https://github.com/cognitohazard/ltspice-mcp.git`, push-disabled, tracking only `upstream/master`; local `master` mirrors `upstream/master`, while Einfacht and fork development live on `dev`).
- `zreflect/` and root `ruff.toml` are sealed by `zreflect/SEAL.json`; `src/` and `tests/` use `pyproject.toml` (`--config pyproject.toml`). Never open upstream PRs carrying Einfacht files.
- Prefer pure Linux `ngspice` (`default = "ngspice"`) with zero Wine dependencies for SPICE simulation and waveform extraction.

## Figures (Course Diagrams & Waveforms)

Take device symbols from a stock symbol library; never hand-draw them from circles and lines.

For LaTeX: use `circuitikz` with the `european` option for IEC box gates (`node[npn]`, `to[R]`, `to[C]`, `to[cI]`, `node[ground]`). If unsure how a device is written in the loaded package, first compile a five-line probe to PNG and confirm the shape matches the textbook before drawing the final figure.

Phasors, complex planes, waveforms, and impedance triangles are pure geometry: use basic TikZ primitives. Any electrical device silhouette switches back to the stock-symbol rule.

Prefer `schemdraw` (Python, MIT) for circuit diagrams when outline text is fine; when SVG `<text>` nodes are required (such as course-site SVGs), use `circuitikz` + `xelatex` + `ctex` + `dvisvgm --pdf --exact --font-format=woff2`.

Matplotlib config for CJK and opaque white background:

```python
matplotlib.rcParams["font.family"] = "sans-serif"
matplotlib.rcParams["font.sans-serif"] = ["Noto Sans CJK SC"] + matplotlib.rcParams["font.sans-serif"]
matplotlib.rcParams["savefig.transparent"] = False
```

Every delivered PNG must pass `deliverables/figures-src/whiten.py --check`.
Every TeX/SVG figure pair must pass `deliverables/figures-src/check_svg_fig.py` (`<text>` > 0, zero raw LaTeX leaks, white RGB PNG), and matplotlib scripts must pass `deliverables/figures-src/collide3.py --all` (`crossed_texts=0`).

Delegate figure work end-to-end to subagents with requirements, available tools, and a hard cap of five iteration rounds in the task prompt. At round five the subagent stops and delivers with a leftover-issues report; the main thread sets requirements, prepares tooling, and performs final acceptance.

## Push Path

- Configure proxy before GitHub network operations: `export https_proxy=http://127.0.0.1:2080 http_proxy=http://127.0.0.1:2080`.
- Fetch via HTTPS (`origin` read-only PAT); push only to `origin` (`ssh://git@github-ArchivalEra/ArchivalEra/ltspice-mcp.git`) after reporting the change summary and code-review verdict and receiving explicit user approval.

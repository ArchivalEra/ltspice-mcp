# STATE.md

> Default simulator: `[[default_simulator]]` (`[[ngspice_tests_files]]` ngspice test modules, `[[figure_qa_scripts]]` figure QA scripts, `[[history_notes]]` notes in `HISTORY/`).
> Ledger totals: `[[py_files]]` Python files (`[[py_lines]]` lines), `[[md_files]]` Markdown files (`[[md_lines]]` lines), seal `[[core_seal]]`.
> Everything below is rendered from `FACTS.json` by `zreflect/facts.py --render-doc`; narrative rationale and tool notes live in `HISTORY/`.

<!-- AUTO:FACTS -->
> This block is rendered by `zreflect/facts.py --render-doc` from `FACTS.json`; **do not edit by hand** (pre-commit recomputes and `git add`s it).
> 'Measured numbers' in the prose are produced only here: to cite one, write `[[key]]`; never copy the number by hand.

| key | value | measured at | replay cmd |
|---|---|---|---|
| `core_seal` | `216cd38715abded2...` | 2026-12-05T17:01:19+0800 | `python3 zreflect/trust.py --verify-seal` |
| `default_simulator` | **ngspice** | 2026-12-05T17:01:19+0800 | `python3 -c "import tomllib;print(tomllib.load(open('ltspice-mcp.toml','rb'))['simulator']['default'])"` |
| `figure_qa_scripts` | **4** | 2026-12-05T17:01:19+0800 | `python3 -c "import glob;print(len(glob.glob('deliverables/figures-src/*.py')))"` |
| `history_notes` | **3** | 2026-12-05T17:01:19+0800 | `python3 -c "import os;print(sum(1 for _,_,fs in os.walk('HISTORY') for f in fs if f.endswith('.md')))"` |
| `md_files` | **254** | 2026-12-05T17:01:19+0800 | `python3 zreflect/facts.py --count -files .md` |
| `md_lines` | **22520** | 2026-12-05T17:01:19+0800 | `python3 zreflect/facts.py --count -md` |
| `ngspice_tests_files` | **10** | 2026-12-05T17:01:19+0800 | `python3 -c "import glob;print(len(glob.glob('tests/test_ngspice_*.py')+glob.glob('tests/test_ngbehavior.py')))"` |
| `py_files` | **618** | 2026-12-05T17:01:19+0800 | `python3 zreflect/facts.py --count -files .py` |
| `py_lines` | **341070** | 2026-12-05T17:01:19+0800 | `python3 zreflect/facts.py --count -lines .py` |

9 facts.
<!-- /AUTO:FACTS -->

<!-- AUTO:GATES -->
> This block is rendered by `zreflect/facts.py --render-doc` from the discovered roster; **do not hand-edit**.
> The execution plane (hooks / CI) reads `registry --run <phase>` -- the phase is a declared field (`runs_at`), not a file name.

| Gate | Phase | What it guards | Knobs consumed | Why it may be off |
|---|---|---|---|---|
| `check_ab.py`（A/B gate） | commit | A/B same-flags invariant (a difference outside the allow axis = confounding variable, A/B void) | `REFLECT_AB` | repos that run no A/B experiments do not need it: spec unset => explicitly not enabled |
| `check_facts.py`（Facts gate） | commit | block agreement / bare numbers / bad citations | `REFLECT_DOC`, `REFLECT_DOCS`, `REFLECT_FACTS`, `REFLECT_NAKED_MIN`, `REFLECT_QUESTIONS` | -- |
| `check_facts_replay.py`（Replay gate） | commit | ledger cmds re-run verbatim (bare-value contract: stdout must equal the value) | `REFLECT_FACTS`, `REFLECT_QUESTIONS`, `REFLECT_REPLAY`, `REFLECT_REPLAY_TIMEOUT` | closes only when REFLECT_REPLAY=off is explicitly set |
| `check_i18n.py`（language coverage gate） | commit | zero-language core output via M(code) and optional language pack sync/coverage | `REFLECT_I18N_ROOT` | -- |
| `check_invariants.py`（Invariants gate） | commit | declarative invariants: repo files must / must not contain a snippet (grep level) | `REFLECT_INVARIANTS` | repos that write no declarative invariants do not need it: spec unset => explicitly not enabled (pluggable) |
| `check_layers.py`（Middle-layer gate） | commit | suite callers invoke target functions directly without pass-through or single-use wrapper middle layers | `REFLECT_LAYERS_ROOT` | -- |
| `check_lint.py`（Static machine check） | commit | ruff's C901/F/E9/B, criteria in ruff.toml -- the 'all clear' must be re-established by every commit, not handwritten into the ledger from a single manual run (R-004) | `REFLECT_LINT_CONFIG` | ruff not installed on this machine (external tool, not a repo dependency) => explicitly not enabled; CI pip-installs it, and there the gate really runs |
| `check_locks.py`（Locked-sources gate） | commit | locked-sources list (content fingerprints of URL + file + sha256) | `REFLECT_LOCKS` | repos that do not pin upstream bytes do not need it: spec unset => explicitly not enabled |
| `check_pins.py`（pin gate） | commit | derived-tree pin consistency (stamp commit / dirty / version string cross-read) | `REFLECT_PINS` | repos without a derived tree do not need it: spec unset => explicitly not enabled |
| `check_questions.py`（Question ledger gate） | commit | an unresolved question must carry a runnable settler | `REFLECT_QUESTIONS` | -- |
| `check_readme_sync.py`（Trilingual README gate） | commit | language versions are three copies of one assertion: structural cross-links + same-batch on every push | `REFLECT_READMES` | a repo that sets REFLECT_READMES to an empty list states it has no README group; unset is different and uses the registry default |
| `check_secrets.py`（Secrets gate） | commit | plain-text credential detection with explicit paths and justified exact exemptions | `REFLECT_SECRETS` | a repo that declares no credential-scanning spec keeps this gate off; a spec named explicitly but absent is a configuration error, never a disable |
| `check_snapshots.py`（module-level snapshot gate） | commit | a mutable global imported across modules is a value copy (stale snapshot): switch to importing the module and reading the attribute | `REFLECT_SNAPSHOT_ROOT` | -- |
| `check_stale.py`（Stale-assertion gate） | commit | sha provenance / retired names / age check | `REFLECT_DOCS`, `REFLECT_FACTS`, `REFLECT_HISTORY_SECS`, `REFLECT_RETIRED`, `REFLECT_STALE_DAYS` | -- |
| `check_world.py`（world gate） | commit | declarative validation target: world reconciliation of a multi-line repo's shared validation environment | `REFLECT_WORLD`, `REFLECT_WORLD_LINE` | a single-line repo does not need it: spec not configured => state it is off |
| `check_explain.py`（Comment discipline） | start-of-work | strict: no docstrings; mismatch: explanation chars within AST complexity budget | `REFLECT_COMMENTS` | only disabled when REFLECT_COMMENTS=off is explicitly set |
| `check_history.py`（History document） | start-of-work | the one carrier where prose is allowed: single file or fold directory must exist and stay off every scan surface | `REFLECT_HISTORY`, `REFLECT_HISTORY_MODE`, `REFLECT_DOCS`, `REFLECT_READMES`, `REFLECT_QUESTIONS`, `REFLECT_FACTS` | a repo that keeps no history document states so by pointing REFLECT_HISTORY at nothing; the exemption then has no subject |
| `doctor.py`（start-of-work doctor） | start-of-work | process / port liveness (probes things that can die => runs_at=start-of-work, not in pre-commit) | `REFLECT_DOCTOR`, `REFLECT_DOCTOR_TIMEOUT` | this repo has no doctor.json spec: no process/port liveness is checked => state it is off |

18 gates; 12 may be disabled.
<!-- /AUTO:GATES -->

import glob
import os
import sys
import tomllib

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_ROOT, "zreflect"))

from facts import count_files, count_lines, count_md_lines, fact  # noqa: E402
from gate import GATE_REPO  # noqa: E402


def _read_default_sim():
    path = os.path.join(GATE_REPO, "ltspice-mcp.toml")
    with open(path, "rb") as fh:
        return str(tomllib.load(fh)["simulator"]["default"])


def _count_history_notes():
    hdir = os.path.join(GATE_REPO, "HISTORY")
    if not os.path.isdir(hdir):
        return 0
    return sum(1 for _, _, fs in os.walk(hdir) for f in fs if f.endswith(".md"))


def measure():
    """Collect repo metrics and ngspice/figure-QA/history ledger facts."""
    return {
        "py_files": fact(
            count_files(GATE_REPO, ".py"),
            "python3 zreflect/facts.py --count -files .py",
            "repo",
        ),
        "md_files": fact(
            count_files(GATE_REPO, ".md"),
            "python3 zreflect/facts.py --count -files .md",
            "repo",
        ),
        "py_lines": fact(
            count_lines(GATE_REPO, ".py"),
            "python3 zreflect/facts.py --count -lines .py",
            "repo",
        ),
        "md_lines": fact(
            count_md_lines(GATE_REPO),
            "python3 zreflect/facts.py --count -md",
            "repo",
        ),
        "default_simulator": fact(
            _read_default_sim(),
            "python3 -c \"import tomllib;print(tomllib.load(open('ltspice-mcp.toml','rb'))['simulator']['default'])\"",
            "config",
        ),
        "ngspice_tests_files": fact(
            len(glob.glob(os.path.join(GATE_REPO, "tests", "test_ngspice_*.py")))
            + len(glob.glob(os.path.join(GATE_REPO, "tests", "test_ngbehavior.py"))),
            "python3 -c \"import glob;print(len(glob.glob('tests/test_ngspice_*.py')+glob.glob('tests/test_ngbehavior.py')))\"",
            "tests",
        ),
        "figure_qa_scripts": fact(
            len(glob.glob(os.path.join(GATE_REPO, "deliverables", "figures-src", "*.py"))),
            "python3 -c \"import glob;print(len(glob.glob('deliverables/figures-src/*.py')))\"",
            "deliverables",
        ),
        "history_notes": fact(
            _count_history_notes(),
            "python3 -c \"import os;print(sum(1 for _,_,fs in os.walk('HISTORY') for f in fs if f.endswith('.md')))\"",
            "history",
        ),
    }

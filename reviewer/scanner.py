"""Walk a project and collect the Python source that makes it up."""

from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}

# One file should never be allowed to eat the whole context window.
MAX_BYTES = 30_000


def iter_python_files(root):
    """Yield every .py file under `root`, skipping the noise directories."""
    root = Path(root)
    for path in sorted(root.rglob("*.py")):
        if SKIP_DIRS.intersection(path.parts):
            continue
        yield path


def read_codebase(root):
    """Return [(relative_path, source)] for every Python file under `root`."""
    root = Path(root)
    files = []

    for path in iter_python_files(root):
        source = path.read_text(encoding="utf-8", errors="replace")
        files.append((str(path.relative_to(root)), source[:MAX_BYTES]))

    return files

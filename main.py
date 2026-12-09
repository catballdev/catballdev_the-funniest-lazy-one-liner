"""Place the adjacent one-line submission in make.fun's requested output folder."""

import os
from pathlib import Path


def write_entry(source: Path, output_dir: Path) -> None:
    """Copy the submission unchanged and make the generated file world-readable."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Copy raw bytes so the submission, including its final newline, stays exact.
    target.write_bytes(source.read_bytes())
    target.chmod(0o644)

script_dir = Path(__file__).resolve().parent
source = script_dir / "line.txt"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
write_entry(source, out_dir)

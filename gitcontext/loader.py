import subprocess
from pathlib import Path

from . import config


def load_files(repo_path: Path):
    output = subprocess.run(
        ["git", "-C", str(repo_path), "ls-files", "-z"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", errors="replace")

    count = 0
    for name in filter(None, output.split("\0")):
        relative = Path(name)
        full = repo_path / relative

        if config.SKIP_DIRS.intersection(relative.parts):
            continue
        if relative.name in config.SKIP_NAMES or name.endswith(config.SKIP_SUFFIXES):
            continue
        # symlinks can point outside the repo
        if full.is_symlink() or not full.is_file():
            continue
        if full.stat().st_size > config.MAX_FILE_BYTES:
            continue

        data = full.read_bytes()
        if b"\0" in data:  # binary file
            continue

        if count == config.MAX_FILES:
            print("File limit reached; remaining files were skipped.")
            return
        count += 1
        yield relative.as_posix(), data.decode("utf-8", errors="replace")
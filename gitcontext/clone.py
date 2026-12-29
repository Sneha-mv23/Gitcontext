import re
import subprocess
from pathlib import Path

from .config import CLONE_DEPTH, REPOS_DIR

URL_PATTERN = re.compile(
    r"https://github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?"
)


def parse_repo_url(url: str) -> tuple[str, str]:
    match = URL_PATTERN.fullmatch(url.strip())
    if not match or match.group(2) in {".", ".."}:
        raise ValueError("Use a URL like https://github.com/owner/repo")
    return match.group(1), match.group(2)


def clone_repo(url: str) -> tuple[str, Path]:
    owner, name = parse_repo_url(url)
    repo_id = f"{owner}__{name}".lower()
    path = REPOS_DIR / repo_id

    if path.exists():
        command = ["git", "-C", str(path), "pull", "--ff-only"]
    else:
        REPOS_DIR.mkdir(parents=True, exist_ok=True)
        clean_url = f"https://github.com/{owner}/{name}.git"
        command = ["git", "clone", "--depth", str(CLONE_DEPTH), clean_url, str(path)]

    subprocess.run(command, check=True)
    return repo_id, path
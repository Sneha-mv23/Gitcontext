import subprocess

from .chunker import Chunk
from .config import MAX_COMMITS


def git(repo_path, *args):
    return subprocess.run(
        ["git", "-C", str(repo_path), *args],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", errors="replace")


def current_commit(repo_path):
    return git(repo_path, "rev-parse", "--short", "HEAD").strip()


def load_commits(repo_id, repo_path):
    log = git(repo_path, "log", "-n", str(MAX_COMMITS), "--name-only",
              "--date=short", "--format=%x01%h%x02%ad%x02%B%x02")
    chunks = []
    for entry in filter(None, log.split("\x01")):
        sha, date, message, files = entry.split("\x02", 3)
        text = f"{date}\n{message.strip()}\nFiles:\n{files.strip()}"[:3000]
        chunks.append(Chunk(repo_id, f"commit {sha}", 0, 0, text,
                            kind="commit", commit=sha))
    return chunks
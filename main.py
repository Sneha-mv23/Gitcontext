import sys

from gitcontext.clone import clone_repo

if len(sys.argv) != 2:
    sys.exit("Usage: python main.py <github-repo-url>")

repo_id, path = clone_repo(sys.argv[1])
print(f"Ready: {repo_id} at {path}")
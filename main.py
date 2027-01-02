import sys

from gitcontext.pipeline import ingest

if len(sys.argv) != 2:
    sys.exit("Usage: python main.py <github-repo-url>")

print(f"Ready: {ingest(sys.argv[1])}")
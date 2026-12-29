import sys

from gitcontext.clone import clone_repo
from gitcontext.chunker import chunk_file
from gitcontext.loader import load_files
from gitcontext.store import index_chunks

if len(sys.argv) != 2:
    sys.exit("Usage: python main.py <github-repo-url>")

repo_id, path = clone_repo(sys.argv[1])
print(f"Ready: {repo_id} at {path}")

chunks = []
for file_path, text in load_files(path):
    chunks.extend(chunk_file(repo_id, file_path, text))

print(f"Created {len(chunks)} chunks")

index_chunks(repo_id, chunks)
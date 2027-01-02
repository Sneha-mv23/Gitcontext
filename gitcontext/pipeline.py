from .chunker import chunk_file
from .clone import clone_repo
from .history import current_commit, load_commits
from .loader import load_files
from .store import index_chunks


def ingest(url: str) -> str:
    repo_id, path = clone_repo(url)
    head = current_commit(path)

    chunks = []
    for file_path, text in load_files(path):
        chunks.extend(chunk_file(repo_id, file_path, text))
    for chunk in chunks:
        chunk.commit = head

    chunks.extend(load_commits(repo_id, path))
    index_chunks(repo_id, chunks)
    return repo_id
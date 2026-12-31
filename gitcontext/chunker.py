from dataclasses import dataclass

from .config import CHUNK_LINES, CHUNK_OVERLAP


@dataclass
class Chunk:
    repo_id: str
    path: str
    start_line: int
    end_line: int
    text: str
    kind: str = "code"
    commit: str = ""


def chunk_file(repo_id: str, path: str, text: str) -> list[Chunk]:
    lines = text.splitlines()
    chunks = []
    for start in range(0, len(lines), CHUNK_LINES - CHUNK_OVERLAP):
        end = min(start + CHUNK_LINES, len(lines))
        chunks.append(Chunk(repo_id, path, start + 1, end, "\n".join(lines[start:end])))
        if end == len(lines):
            break
    return chunks
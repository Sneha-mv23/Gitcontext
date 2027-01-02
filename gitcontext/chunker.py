from dataclasses import dataclass

from .config import CHUNK_LINES, CHUNK_OVERLAP, MAX_UNIT_LINES
from .parser import find_spans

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
    lines = text.split("\n")
    chunks = []

    def add(start, end):
        limit = MAX_UNIT_LINES if end - start <= MAX_UNIT_LINES else CHUNK_LINES
        while start < end:
            stop = min(start + limit, end)
            body = "\n".join(lines[start:stop])
            if body.strip():
                chunks.append(Chunk(repo_id, path, start + 1, stop, body))
            if stop == end:
                break
            start = stop - CHUNK_OVERLAP

    position = 0
    for start, end in find_spans(path, text):
        if start < position:
            continue
        add(position, start)  # code between functions
        add(start, end)       # the function or class itself
        position = end
    add(position, len(lines))
    return chunks
import json
import time
import sys
from pathlib import Path

from gitcontext.store import search

repo_id, question_file = sys.argv[1], sys.argv[2]
questions = json.loads(Path(question_file).read_text(encoding="utf-8"))
found = 0
start = time.perf_counter()

for item in questions:
    paths = [hit.payload["path"] for hit in search(repo_id, item["question"])]
    ok = item["file"] in paths
    found += ok
    print("PASS" if ok else "MISS", item["question"])

average = (time.perf_counter() - start) / len(questions)
print(f"Recall@5: {found / len(questions):.0%} ({found}/{len(questions)})")
print(f"Average search time: {average:.2f}s")
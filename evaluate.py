import json
import time
from pathlib import Path

from gitcontext.store import search

questions = json.loads(Path("eval/questions.json").read_text(encoding="utf-8"))
found = 0
start = time.perf_counter()

for item in questions:
    paths = [hit.payload["path"] for hit in search("pallets__click", item["question"])]
    ok = item["file"] in paths
    found += ok
    print("PASS" if ok else "MISS", item["question"])

average = (time.perf_counter() - start) / len(questions)
print(f"Recall@5: {found / len(questions):.0%} ({found}/{len(questions)})")
print(f"Average search time: {average:.2f}s")
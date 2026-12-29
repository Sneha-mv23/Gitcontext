import sys

from gitcontext.store import search

if len(sys.argv) != 3:
    sys.exit('Usage: python search.py <repo_id> "question"')

for hit in search(sys.argv[1], sys.argv[2]):
    p = hit.payload
    print(f"{hit.score:.3f}  {p['path']}  lines {p['start_line']}-{p['end_line']}")
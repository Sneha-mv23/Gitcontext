import sys

from gitcontext.answer import answer

if len(sys.argv) != 3:
    sys.exit('Usage: python ask.py <repo_id> "question"')

text, sources = answer(sys.argv[1], sys.argv[2])
print(text)
print("\nRetrieved:")
for s in sources:
    print(f"- {s['path']}:{s['start_line']}-{s['end_line']}")
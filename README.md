# GitContext
Ask questions about a public GitHub repository and get answers that cite files, lines and commits.

## Features
- Function and class chunking for Python, JavaScript and TypeScript (line-based for other files)
- Hybrid search: embeddings and BM25, merged with Reciprocal Rank Fusion
- Source code ranked above tests, docs and examples
- Commit history search for questions about changes

## Setup (Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Create a `.env` file containing `GEMINI_API_KEY=your_key`, then run:
```
streamlit run app.py
```

## How the files connect
Indexing: `app.py` or `main.py` → `pipeline.py` → `clone.py` → `history.py` → `loader.py` → `chunker.py` (uses `parser.py`) → `store.py` (uses `embedder.py`)

Asking: `app.py` or `ask.py` → `answer.py` → `store.py` → Gemini

| File (in `gitcontext/`) | Job |
|---|---|
| `config.py` | Settings |
| `clone.py` | Checks the URL and clones the repo |
| `history.py` | Reads commits |
| `loader.py` | Filters and reads files |
| `parser.py` | Finds functions and classes |
| `chunker.py` | Splits files into chunks |
| `embedder.py` | Turns text into vectors |
| `store.py` | Saves and searches chunks |
| `answer.py` | Builds the prompt and asks Gemini |
| `pipeline.py` | Runs all the indexing steps |

`search.py` tests retrieval alone, and `evaluate.py` measures Recall@5 using `eval/`.

## Results
| Repo | Questions | Recall@5 |
|---|---|---|
| Click (used for tuning) | 30 | 93% |
| Flask (not used for tuning) | 10 | 90% |

## Limitations
- Public repos only, with up to 2,000 files and 500 recent commits
- Reads commit messages and file names, not line changes
- Retrieved code is sent to Gemini
- Run only one program at a time against the local database
- Answer accuracy has not been measured systematically
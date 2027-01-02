from pathlib import Path

REPOS_DIR = Path("data/repos")   # where cloned repos are saved
CLONE_DEPTH = 500                # limits how much history is downloaded
MAX_FILES = 2000
MAX_FILE_BYTES = 200_000
CHUNK_LINES = 60
CHUNK_OVERLAP = 10
SKIP_DIRS = {"node_modules", "dist", "build", "vendor", ".venv"}
SKIP_NAMES = {"package-lock.json", "yarn.lock", "poetry.lock", "pnpm-lock.yaml"}
SKIP_SUFFIXES = (".min.js", ".min.css", ".map", ".svg")
QDRANT_DIR = "data/qdrant"
COLLECTION = "chunks_hybrid"
EMBED_MODEL = "jinaai/jina-embeddings-v2-base-code"
VECTOR_SIZE = 768
LLM_MODEL = "gemini-3.5-flash-lite"
LOW_PRIORITY_DIRS = {"tests", "docs", "examples"}
LOW_PRIORITY_WEIGHT = 0.5
MAX_COMMITS = 500
MAX_UNIT_LINES = 120   # larger functions get split
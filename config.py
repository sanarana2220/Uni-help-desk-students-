from pathlib import Path

ROOT = Path(__file__).parent
INDEX_PATH = ROOT / "vector_store" / "index.faiss"
CHUNKS_PATH = ROOT / "vector_store" / "chunks.json"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-120b"   # cheaper option: "openai/gpt-oss-20b"

TOP_K = 4
MIN_SCORE = 0.25          # chunks scoring below this are ignored
MAX_QUESTION_CHARS = 500
NOT_FOUND = "I couldn't find this in the university documents"

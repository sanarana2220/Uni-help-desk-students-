import json

import faiss
from sentence_transformers import SentenceTransformer

import config


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(str(config.INDEX_PATH))
        with open(config.CHUNKS_PATH, encoding="utf-8") as f:
            self.chunks = json.load(f)
        if self.index.ntotal != len(self.chunks):
            raise ValueError("index.faiss and chunks.json do not match")
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)

    def search(self, question):
        query = self.model.encode([question], normalize_embeddings=True).astype("float32")
        scores, ids = self.index.search(query, config.TOP_K)
        results = []
        for score, i in zip(scores[0], ids[0]):
            if i < 0 or score < config.MIN_SCORE:
                continue
            chunk = self.chunks[i]
            if chunk.get("audience") != "student":
                continue
            results.append({**chunk, "score": float(score)})
        return results

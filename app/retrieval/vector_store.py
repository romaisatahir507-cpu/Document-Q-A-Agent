# Vector Store (FAISS)

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL

class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.index = None
        self.text_chunks = []

    def build_index(self, chunks):
        self.text_chunks = chunks
        embeddings = self.model.encode(chunks)

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(np.array(embeddings))

    def search(self, query, top_k):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding), top_k)

        results = [self.text_chunks[i] for i in indices[0]]
        return results
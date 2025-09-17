import faiss
import numpy as np

class FaissIndex:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)

    def add_embeddings(self, embeddings):
        self.index.add(np.array(embeddings).astype(np.float32))

    def search(self, query_embedding, k=1):
        D, I = self.index.search(np.array([query_embedding]).astype(np.float32), k)
        return I[0], D[0]

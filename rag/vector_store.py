import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


class SHLVectorStore:

    def __init__(self):
        self.documents = []
        self.index = None

    def load_catalog(self, path="data/catalog.json"):

        with open(path, "r", encoding="utf-8") as f:
            self.documents = json.load(f)

        vectors = []

        for doc in self.documents:

            text = " ".join([
                doc.get("name", ""),
                doc.get("description", ""),
                doc.get("skills", ""),
                doc.get("test_type", "")
            ])

            vectors.append(model.encode(text))

        vectors = np.array(vectors).astype("float32")

        dimension = vectors.shape[1]

        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(vectors)

    def search(self, query, top_k=5):

        query_vector = np.array(
            [model.encode(query)]
        ).astype("float32")

        distances, indices = self.index.search(query_vector, top_k)

        results = []

        for idx in indices[0]:
            results.append(self.documents[idx])

        return results


vector_store = SHLVectorStore()
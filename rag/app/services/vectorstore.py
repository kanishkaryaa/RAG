import faiss
import numpy as np

index = None
documents = []

def create_index(chunks, embeddings):
    global index, documents

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)

    vectors = np.array(embeddings).astype("float32")
    index.add(vectors)

    documents = [{"content": chunk} for chunk in chunks]


def search(query_embedding, k=5):
    global index, documents

    if index is None:
        return []

    query_vector = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_vector, k)

    results = []
    for idx in indices[0]:
        if idx < len(documents):
            results.append(documents[idx])

    return results
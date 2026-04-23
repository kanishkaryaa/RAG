from sentence_transformers import CrossEncoder

model = None

def get_model():
    global model
    if model is None:
        model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
    return model


def rerank(query, documents, top_k=3):
    texts = [doc["content"] for doc in documents]
    pairs = [(query, text) for text in texts]

    model = get_model()
    scores = model.predict(pairs)

    scored_docs = list(zip(documents, scores))
    ranked_docs = sorted(scored_docs, key=lambda x: x[1], reverse=True)

    return [doc for doc, _ in ranked_docs[:top_k]]
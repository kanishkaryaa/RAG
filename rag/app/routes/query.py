from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.embedding import get_embeddings
from app.services.vectorstore import search
from app.services.generator import stream_response
from app.services.memory import add_message, get_history, clear_history

# Optional: reranker (safe import)
try:
    from app.services.reranker import rerank
    RERANK_AVAILABLE = True
except:
    RERANK_AVAILABLE = False

router = APIRouter()

@router.get("/query")
def query(q: str):
    # Store user message
    add_message("user", q)

    # Embed query
    query_embedding = get_embeddings([q])

    # Retrieve
    retrieved_chunks = search(query_embedding)
    retrieved_chunks = retrieved_chunks[:3]

    # Build context
    context = "\n".join([doc["content"] for doc in retrieved_chunks])

    # History
    history = get_history()
    history_text = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in history]
    )

    # Prompt
    prompt = f"""
You are a helpful AI assistant.

Conversation History:
{history_text}

Context:
{context}

Answer the user's question clearly.

Question: {q}
"""

    # Streaming generator
    def generate():
        full_response = ""

        for chunk in stream_response(prompt):
            full_response += chunk
            yield chunk

        add_message("assistant", full_response)

    return StreamingResponse(generate(), media_type="text/plain")
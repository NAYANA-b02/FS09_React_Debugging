from fastapi import APIRouter
from pydantic import BaseModel, Field

from knowledge_base.knowledge_base import model, collection

router = APIRouter()


class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)


@router.post("/search")
def search_similar_tickets(request: SearchRequest):

    # Convert the user's query into an embedding
    query_embedding = model.encode(request.query).tolist()

    # Search the ChromaDB collection
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(request.top_k, collection.count())
    )

    suggestions = []

    if results["ids"]:
        for i, ticket_id in enumerate(results["ids"][0]):
            distance = results["distances"][0][i]

            # Convert distance into a bounded relevance score
            score = 1 / (1 + distance)

            suggestions.append({
                "ticket_id": ticket_id,
                "title": results["metadatas"][0][i]["title"],
                "status": results["metadatas"][0][i]["status"],
                "description": results["documents"][0][i],
                "similarity_score": round(score, 4)
            })

    return {
        "query": request.query,
        "total_suggestions": len(suggestions),
        "suggestions": suggestions
    }
from fastapi import APIRouter

from app.vectorstore.client import create_collection, add_document, search

router = APIRouter()


@router.post("/vector/init")
def init_vector():
    create_collection()
    return {"status": "collection created"}


@router.post("/vector/add")
def add_sample():
    add_document("AI is transforming the world.")
    add_document("Vector databases store embeddings.")
    add_document("Retrieval Augmented Generation improves accuracy.")
    return {"status": "documents added"}


@router.get("/vector/search")
def search_test(query: str):
    results = search(query)
    return {"results": results}

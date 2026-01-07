from fastapi import APIRouter
from app.indexing.indexer import index_documents
from app.indexing.search import search_documents

router = APIRouter()

@router.post("/index")
def index():
    total = index_documents()
    return {
        "message": "Documentos indexados correctamente",
        "total_documents": total
    }

@router.get("/search")
def search(query: str):
    results = search_documents(query)
    return results

import pickle
from sklearn.metrics.pairwise import cosine_similarity

INDEX_DIR = "index"

def search_documents(query: str, top_k: int = 10):
    # Cargar vectorizador
    with open(f"{INDEX_DIR}/vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)

    # Cargar matriz TF-IDF y nombres
    with open(f"{INDEX_DIR}/tfidf.pkl", "rb") as f:
        tfidf_matrix, doc_names = pickle.load(f)

    # Vectorizar la consulta
    query_vector = vectorizer.transform([query])

    # Similaridad coseno
    similarities = cosine_similarity(query_vector, tfidf_matrix)[0]

    # Ranking
    ranked = sorted(
        zip(doc_names, similarities),
        key=lambda x: x[1],
        reverse=True
    )

    # Filtrar resultados relevantes
    results = [
        {"document": doc, "score": float(score)}
        for doc, score in ranked
        if score > 0
    ]

    return results[:top_k]

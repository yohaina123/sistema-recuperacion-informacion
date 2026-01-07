import os
import pickle
from .tfidf import build_vectorizer

DATA_DIR = "data/documents"
INDEX_DIR = "index"

def index_documents():
    documents = []
    doc_names = []

    for filename in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, filename)
        with open(path, encoding="utf-8") as f:
            documents.append(f.read())
            doc_names.append(filename)

    vectorizer = build_vectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Guardar índice
    os.makedirs(INDEX_DIR, exist_ok=True)

    with open(f"{INDEX_DIR}/vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    with open(f"{INDEX_DIR}/tfidf.pkl", "wb") as f:
        pickle.dump((tfidf_matrix, doc_names), f)

    return len(documents)

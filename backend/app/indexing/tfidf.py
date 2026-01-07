from sklearn.feature_extraction.text import TfidfVectorizer
from app.preprocessing.pipeline import preprocess

def build_vectorizer():
    """
    Crea un vectorizador TF-IDF usando el pipeline de preprocesamiento.
    """
    return TfidfVectorizer(
        tokenizer=preprocess,
        lowercase=True
    )

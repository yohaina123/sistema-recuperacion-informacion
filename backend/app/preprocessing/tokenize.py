import nltk
from nltk.tokenize import word_tokenize

# Descarga explícita de recursos necesarios
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

def tokenize(text: str) -> list[str]:
    """
    Convierte un texto en tokens en minúsculas.
    """
    return word_tokenize(text.lower())

import nltk
from nltk.corpus import stopwords

# Recursos
nltk.download("stopwords", quiet=True)

STOPWORDS_ES = set(stopwords.words("spanish"))

def remove_stopwords(tokens: list[str]) -> list[str]:
    """
    Elimina stopwords y tokens no alfabéticos.
    """
    return [
        t for t in tokens
        if t.isalpha() and t not in STOPWORDS_ES
    ]

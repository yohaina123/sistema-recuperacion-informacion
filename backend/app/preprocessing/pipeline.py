from .tokenize import tokenize
from .stopwords import remove_stopwords
from .lemmatize import lemmatize

def preprocess(text: str) -> list[str]:
    """
    Pipeline completo de preprocesamiento léxico.
    """
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    tokens = lemmatize(tokens)
    return tokens

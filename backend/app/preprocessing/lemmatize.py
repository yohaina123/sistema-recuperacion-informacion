import nltk
from nltk.stem import WordNetLemmatizer

nltk.download("wordnet", quiet=True)

lemmatizer = WordNetLemmatizer()

def lemmatize(tokens: list[str]) -> list[str]:
    """
    Reduce los tokens a su forma base (lema).
    """
    return [lemmatizer.lemmatize(t) for t in tokens]

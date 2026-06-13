from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List
import numpy as np

def vectorize_titles(titles: List[str], max_features: int = 500) -> np.ndarray:
    """Convert titles to TF-IDF vectors."""

    vectorizer = TfidfVectorizer(stop_words='english', max_features=max_features)
    tfidf_matrix = vectorizer.fit_transform(titles)
    return tfidf_matrix

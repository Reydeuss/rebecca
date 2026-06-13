from sklearn.cluster import DBSCAN
import numpy as np

def cluster_vectors(vectors: np.ndarray, eps: float = 0.5, min_samples: int = 2) -> np.ndarray:
    """Cluster TF-IDF vectors using DBSCAN with cosine distance."""
    clustering = DBSCAN(eps=eps, min_samples=min_samples, metric='cosine')
    labels: np.ndarray = clustering.fit_predict(vectors)
    return labels

import numpy as np
from fastembed import TextEmbedding
from typing import List

# The model loads once and is reused for all calls
_model = None

def get_embedder():
    global _model
    if _model is None:
        # This automatically uses the ONNX version of all-MiniLM-L6-v2[reference:1]
        _model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return _model

def embed_titles(titles: List[str]) -> np.ndarray:
    """Generate dense embeddings for a list of titles."""
    model = get_embedder()
    # `embed` returns a generator, we convert it to a list of numpy arrays
    embeddings: list[np.ndarray] = list(model.embed(titles))
    # Vertically stack the arrays into a single matrix
    return np.vstack(embeddings)

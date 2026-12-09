import numpy as np


def cosine_similarity(query, documents):
    """Cosine similarity between a query vector and each document vector."""
    query = np.asarray(query, dtype=float)
    query_norm = np.linalg.norm(query)
    lst = []

    for document in documents:
        doc = np.asarray(document, dtype=float)
        doc_norm = np.linalg.norm(doc)

        if query_norm == 0 or doc_norm == 0:
            lst.append(0.0)
        else:
            lst.append(np.dot(query, doc) / (query_norm * doc_norm))

    return np.asarray(lst)

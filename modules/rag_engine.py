
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def build_index(documents):
    if not documents:
        raise ValueError("No readable PDF text was found.")

    model = SentenceTransformer(MODEL_NAME)

    texts = [d["text"] for d in documents]

    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    vectors = np.asarray(vectors, dtype="float32")

    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)

    return {
        "index": index,
        "documents": documents,
        "model": model,
        "count": len(documents),
        "files": len(set(d["source"] for d in documents))
    }


def retrieve(query, index_data, top_k=5):
    if not query or not query.strip():
        return []

    if not index_data or not index_data.get("documents"):
        return []

    q = index_data["model"].encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    q = np.asarray(q, dtype="float32")

    total_documents = len(index_data["documents"])

    scores, ids = index_data["index"].search(
        q,
        min(top_k, total_documents)
    )

    results = []

    for score, idx in zip(scores[0], ids[0]):
        if idx < 0:
            continue

        item = dict(index_data["documents"][int(idx)])
        item["score"] = float(score)

        results.append(item)

    return results

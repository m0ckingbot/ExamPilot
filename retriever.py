import numpy as np

from embedder import create_embedding
from vector_store import load_index


def search(question, subject, top_k=3):
    vectors, chunks = load_index(subject)

    query = np.array(create_embedding(question))

    similarities = (vectors @ query) / (
        np.linalg.norm(vectors, axis=1)
        * np.linalg.norm(query)
    )

    best_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append({
            **chunks[index],
            "score": float(similarities[index])
        })

    return results


if __name__ == "__main__":
    question = input("Ask a question: ")

    results = search(question, "CSS")

    for result in results:
        print("\n" + "=" * 50)
        print(f"Score: {result['score']:.4f}")
        print(f"File: {result['filename']}")
        print(f"Page: {result['page']}")
        print(result["text"][:500])

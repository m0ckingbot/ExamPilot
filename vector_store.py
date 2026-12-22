import json
import numpy as np
from pathlib import Path

from embedder import create_embedding
from chunker import create_chunks
from pdf_reader import extract_pdfs, get_subjects


STORE_DIR = Path(__file__).resolve().parent / "vector_store"
STORE_DIR.mkdir(exist_ok=True)


def build_index(subject):
    pages = extract_pdfs(subject)
    chunks = create_chunks(pages)

    if not chunks:
        print("No chunks found.")
        return

    vectors = []

    for i, chunk in enumerate(chunks):
        print(f"Embedding {i + 1}/{len(chunks)}")

        vector = create_embedding(chunk["text"])
        vectors.append(vector)

    vectors = np.array(vectors, dtype=np.float32)

    np.savez_compressed(
        STORE_DIR / f"{subject}.npz",
        vectors=vectors,
        chunks=json.dumps(chunks, ensure_ascii=False)
    )

    print(f"\nSuccessfully indexed {subject}")
    print(f"Vector shape: {vectors.shape}")


def load_index(subject):
    with np.load(STORE_DIR / f"{subject}.npz") as data:
        vectors = data["vectors"]
        chunks = json.loads(data["chunks"].item())

    return vectors, chunks


if __name__ == "__main__":
    build_index("CSS")

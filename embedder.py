from llm import client
from chunker import create_chunks
from pdf_reader import extract_pdfs


def create_embedding(text):
    response = client.embeddings.create(
        model="qwen3-embedding:0.6b",
        input=text
    )

    return response.data[0].embedding


if __name__ == "__main__":
    pages = extract_pdfs("CSS")
    chunks = create_chunks(pages)

    if chunks:
        vector = create_embedding(chunks[0]["text"])

        print("\nOriginal text:")
        print(chunks[0]["text"])

        print(f"\nVector dimensions: {len(vector)}")

        print("\nFirst 10 values:")
        print(vector[:10])

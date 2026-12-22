from pdf_reader import extract_pdfs


def create_chunks(pages, chunk_size=1000, overlap=150):
    if not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunks.append({
                **page,
                "chunk_id": len(chunks),
                "text": text[start:end]
            })

            if end >= len(text):
                break

            start = end - overlap

    return chunks


if __name__ == "__main__":
    pages = extract_pdfs("CSS")
    chunks = create_chunks(pages)

    print(f"\nTotal pages: {len(pages)}")
    print(f"Total chunks: {len(chunks)}")

    if chunks:
        print("\nSample chunk:")
        print(chunks[0])

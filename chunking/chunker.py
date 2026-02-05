import json


def chunk_text(text, chunk_size=400, overlap=80):

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)
        chunks.append(chunk)

        start = end - overlap  # move back for overlap

        if start < 0:
            start = 0

    return chunks


def create_chunks_from_structured(structured_data):

    all_chunks = []

    for item in structured_data:

        page_chunks = chunk_text(item["content"])

        for i, chunk in enumerate(page_chunks):

            all_chunks.append(
                {
                    "chunk_id": f'{item["page_id"]}_chunk_{i+1}',
                    "pdf_name": item["pdf_name"],
                    "page": item["page"],
                    "content": chunk,
                    "source": item["source"],
                }
            )

    return all_chunks

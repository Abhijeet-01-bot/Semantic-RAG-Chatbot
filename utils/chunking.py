from sentence_transformers import SentenceTransformer

# Load embedding model (only if needed in future)
model = SentenceTransformer("D:/Rag_chatbot/models")


def semantic_chunk(text, max_tokens=500):
    """
    Splits text into semantically meaningful chunks
    using sentence grouping (not fixed size)
    """

    sentences = text.split(". ")

    chunks = []
    current_chunk = []
    current_length = 0

    for sent in sentences:

        sent_length = len(sent.split())

        # if adding this sentence exceeds limit
        if current_length + sent_length > max_tokens:
            chunks.append(". ".join(current_chunk))
            current_chunk = []
            current_length = 0

        current_chunk.append(sent)
        current_length += sent_length

    if current_chunk:
        chunks.append(". ".join(current_chunk))

    return chunks


def chunk_blocks(blocks):
    """
    Main function used by ingest.py
    Converts full blocks → list of chunks
    """

    all_chunks = []

    for block in blocks:

        text = block.get("content", "")

        if not text.strip():
            continue

        chunks = semantic_chunk(text)

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "metadata": {
                    "source_file": block.get("source_file", ""),
                    "page": block.get("page", "")
                }
            })

    return all_chunks
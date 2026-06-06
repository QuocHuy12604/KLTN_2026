from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
def split_documents(
    text,
    max_length=700
):

    chunks = []
    current_chunk = ""

    paragraphs = text.split("\n")

    for paragraph in paragraphs:

        if len(current_chunk) + len(paragraph) < max_length:
            current_chunk += paragraph + "\n"
        else:
            chunks.append(current_chunk.strip())
            current_chunk = paragraph + "\n"

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks


def build_vector_index(documents):

    embeddings = model.encode(
        documents,
        convert_to_numpy=True
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(
        embeddings.astype("float32")
    )

    return index, embeddings


def vector_rag_search(
    query,
    documents,
    top_k=3
):

    if not documents:
        return "Không tìm thấy dữ liệu nội bộ phù hợp."

    index, embeddings = build_vector_index(documents)

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        if idx < len(documents):
            results.append(
                documents[idx]
            )

    if not results:
        return "Không tìm thấy dữ liệu nội bộ phù hợp."

    return "\n\n".join(results)


def build_rag_context(
    query,
    txt_data,
    csv_data
):

    all_internal_data = f"""
TXT:
{txt_data}

CSV:
{csv_data}
"""

    documents = split_documents(
        all_internal_data
    )

    return vector_rag_search(
        query,
        documents,
        top_k=3
    )
from sentence_transformers import SentenceTransformer


MODEL_NAME = "intfloat/multilingual-e5-base"


def load_embedding_model():
    model = SentenceTransformer(MODEL_NAME)
    return model


def generate_document_embeddings(chunks, model):
    texts = [
        "passage: " + chunk.page_content
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings


def generate_query_embedding(query, model):
    text = "query: " + query

    embedding = model.encode(
        [text],
        normalize_embeddings=True
    )

    return embedding
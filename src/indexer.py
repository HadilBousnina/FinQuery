
import chromadb

from src.storage import load_chunks
from src.embedding import (
    load_embedding_model,
    generate_document_embeddings
)
from src.vector_store import (
    get_collection,
    DB_PATH,
    COLLECTION_NAME
)


def reset_collection():
    client = chromadb.PersistentClient(path=DB_PATH)

    try:
        client.delete_collection(name=COLLECTION_NAME)
        print("Ancienne collection supprimée.")
    except Exception:
        pass

    print("Collection réinitialisée.")


def index_documents():
    chunks = load_chunks()

    model = load_embedding_model()
    embeddings = generate_document_embeddings(chunks, model)

    reset_collection()
    collection = get_collection()

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    documents = [chunk.page_content for chunk in chunks]

    metadatas = []
    for chunk in chunks:
        metadata = {
            key: value
            for key, value in chunk.metadata.items()
            if isinstance(value, (str, int, float, bool))
        }
        metadatas.append(metadata)

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print("\n--- Indexation terminée ---")
    print(f"Chunks indexés : {collection.count()}")


if __name__ == "__main__":
    index_documents()

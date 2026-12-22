
import chromadb


DB_PATH = "data/processed/chroma_db"
COLLECTION_NAME = "financial_documents"


def get_collection():

    client = chromadb.PersistentClient(path=DB_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    return collection

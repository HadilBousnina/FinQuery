from src.embedding import (
    load_embedding_model,
    generate_query_embedding
)

from src.vector_store import get_collection


def retrieve_documents(query, top_k=5):

    # 1. Charger le modèle
    model = load_embedding_model()

    # 2. Transformer la question en embedding
    query_embedding = generate_query_embedding(
        query,
        model
    )

    # 3. Accéder à ChromaDB
    collection = get_collection()

    # 4. Rechercher les chunks les plus similaires
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    return results


if __name__ == "__main__":

    query = "What was the amount of customer deposits in 2025?"

    results = retrieve_documents(query, top_k=5)

    print("\n========== RÉSULTATS DU RETRIEVER ==========")

    for i, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        print(f"\n--- Résultat {i + 1} ---")
        print("Source :", metadata.get("source"))
        print("Page :", metadata.get("page"))
        print("Distance :", round(distance, 4))
        print("Contenu :", document[:500])

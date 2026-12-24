
from FlagEmbedding import FlagReranker


MODEL_NAME = "BAAI/bge-reranker-v2-m3"

# Chargement du modèle
reranker = FlagReranker(
    MODEL_NAME,
    use_fp16=True
)


def rerank_documents(query, results, top_n=5):
    """
    Reclasse les passages récupérés par Chroma
    selon leur pertinence par rapport à la question.
    """

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    if not documents:
        return results

    # Créer les paires question / passage
    pairs = [
        [query, document]
        for document in documents
    ]

    # Calculer les scores de pertinence
    scores = reranker.compute_score(
        pairs,
        normalize=True
    )

    if isinstance(scores, (int, float)):
        scores = [scores]

    # Trier les passages par score décroissant
    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_n]

    # Construire les résultats reclassés
    reranked_results = {
        "documents": [[documents[i] for i in ranked_indices]],
        "metadatas": [[metadatas[i] for i in ranked_indices]],
        "distances": [[distances[i] for i in ranked_indices]],
        "reranker_scores": [[scores[i] for i in ranked_indices]]
    }

    return reranked_results


if __name__ == "__main__":

    from src.retriever import retrieve_documents

    question = (
        "Quel est le montant des dépôts de la clientèle "
        "de la BIAT en 2025 ?"
    )

    # 1. Recherche initiale : 30 candidats
    results = retrieve_documents(question, top_k=30)

    # 2. Vérification de la présence du passage recherché
    print("\n========== CANDIDATE CHECK ==========")

    for i, document in enumerate(results["documents"][0]):

        if "22 291" in document:
            print(f"\nCandidate {i + 1}")
            print("Page :", results["metadatas"][0][i].get("page"))
            print("Content :", document[:800])

    print("\nNombre de candidats :", len(results["documents"][0]))

    # 3. Reranking : sélection des 5 meilleurs passages
    reranked = rerank_documents(
        question,
        results,
        top_n=5
    )

    # 4. Affichage des résultats
    print("\n========== RERANKING RESULTS ==========")

    for i, document in enumerate(reranked["documents"][0]):

        metadata = reranked["metadatas"][0][i]
        score = reranked["reranker_scores"][0][i]

        print(f"\n--- Result {i + 1} ---")
        print("Score :", round(score, 4))
        print("Source :", metadata.get("source"))
        print("Page :", metadata.get("page"))
        print("Content :", document[:500])

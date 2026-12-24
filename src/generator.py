
import ollama

from src.retriever import retrieve_documents
from src.reranker import rerank_documents

MODEL_NAME = "gemma3:4b"


def build_context(results):
    """Construit le contexte à partir des passages récupérés."""

    contexts = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for i, document in enumerate(documents):
        metadata = metadatas[i]

        source = metadata.get("source", "Source inconnue")
        page = metadata.get(
            "pdf_page_number",
            metadata.get("page", 0) + 1
        )

        context = f"""
[Source {i + 1}]
Document : {source}
Page : {page}
Contenu :
{document}
"""
        contexts.append(context)

    return "\n".join(contexts)


def build_prompt(query, context):
    """Construit le prompt adapté aux questions financières."""

    return f"""
Tu es un assistant spécialisé dans l'analyse financière
et bancaire.

Tu dois répondre à la question en utilisant exclusivement
les informations du contexte.

RÈGLES IMPORTANTES :

1. IDENTIFICATION DE L'ENTITÉ :
   - Identifie précisément la banque ou l'entité concernée.
   - Ne confonds jamais les données d'une banque avec
     les données globales du secteur bancaire.
   - Ne mélange pas les chiffres de différentes banques.

2. EXACTITUDE FINANCIÈRE :
   - Vérifie que le chiffre correspond à la question.
   - Distingue les données individuelles et consolidées.
   - Respecte les périodes, unités et devises.
   - Ne sélectionne pas un chiffre simplement parce
     qu'il apparaît dans un passage pertinent.

3. SOURCES :
   - Cite le numéro de la source et la page.
   - Utilise la source qui contient directement
     l'information demandée.
   - Ne cite pas une source qui concerne une autre entité.

4. LANGUE :
   - Réponds dans la même langue que la question.

5. FIABILITÉ :
   - N'invente aucune donnée.
   - Si plusieurs chiffres correspondent à des entités
     différentes, explique cette distinction.
   - Si l'information demandée est absente, indique-le.

CONTEXTE DOCUMENTAIRE :
{context}

QUESTION :
{query}

Réponds de manière claire, précise et concise.
"""


def generate_answer(query, top_k=5):
    """Récupère, rerank et exploite les passages avec Gemma."""

    # 1. Retrieval
    results = retrieve_documents(query, top_k=30)

    # 2. Diagnostic des candidats
    print("\n========== CANDIDATE CHECK ==========")

    for i, document in enumerate(results["documents"][0]):
        if "22 291" in document:
            print(f"\nCandidate {i + 1}")
            print("Page :", results["metadatas"][0][i].get("page"))
            print("Content :", document[:800])

    print("\nNombre de candidats :", len(results["documents"][0]))

    # 3. Reranking
    results = rerank_documents(
        query,
        results,
        top_n=top_k
    )

    # 4. Construction du contexte
    context = build_context(results)

    # 5. Construction du prompt
    prompt = build_prompt(query, context)

    # 6. Génération avec Gemma
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.1
        }
    )

    answer = response["message"]["content"]

    # 7. Préparation des sources
    sources = []

    for i, metadata in enumerate(results["metadatas"][0]):
        sources.append({
            "source_id": f"S{i + 1}",
            "file": metadata.get("source"),
            "page": metadata.get(
                "pdf_page_number",
                metadata.get("page", 0) + 1
            ),
            "content": results["documents"][0][i]
        })

    return {
        "question": query,
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = "Quel est le montant des dépôts de la clientèle de la BIAT en 2025 ?"

    result = generate_answer(question)

    print("\n========== FINANCIAL RAG ==========")
    print("\nQuestion :", result["question"])
    print("\nRéponse :\n", result["answer"])

    print("\n========== SOURCES RETRIEVED ==========")

    for source in result["sources"]:
        print(f"\n[{source['source_id']}]")
        print("Document :", source["file"])
        print("Page :", source["page"])
        print("Extrait :", source["content"][:400])

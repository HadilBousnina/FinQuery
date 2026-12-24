from src.retriever import retrieve_documents

question = "What was BIAT's customer deposit amount in 2025?"

results = retrieve_documents(question, top_k=30)

for i, document in enumerate(results["documents"][0]):

    print(f"\n========== CANDIDATE {i + 1} ==========")
    print("Page:", results["metadatas"][0][i].get("page"))
    print("Content:", document[:500])
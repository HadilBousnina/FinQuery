
from src.document_loader import load_pdf_documents
from src.text_cleaner import clean_documents
from src.chunker import split_documents

from src.embedding import (
    load_embedding_model,
    generate_document_embeddings,
    generate_query_embedding
)


# 1. Préparer les chunks
docs = load_pdf_documents("data/raw/public")
cleaned_docs = clean_documents(docs)
chunks = split_documents(cleaned_docs)

# 2. Charger le modèle
model = load_embedding_model()

# 3. Tester sur 3 chunks
sample_chunks = chunks[:3]

embeddings = generate_document_embeddings(
    sample_chunks,
    model
)

print("Shape des embeddings :", embeddings.shape)

# 4. Tester une question
query = "Quel est le montant total des dépôts de la clientèle de la BIAT en 2025 ?"

query_embedding = generate_query_embedding(
    query,
    model
)

print("Shape de la question :", query_embedding.shape)

# 5. Vérifier la dimension
print("Dimension d'un embedding :", embeddings.shape[1])

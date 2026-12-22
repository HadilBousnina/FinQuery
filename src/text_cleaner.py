
import re
from langchain_core.documents import Document


def clean_text(text: str) -> str:

    # Remplacer les espaces insécables
    text = text.replace("\u00a0", " ")

    # Supprimer les caractères de contrôle inutiles
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)

    # Nettoyer les espaces au début et à la fin des lignes
    lines = [line.strip() for line in text.splitlines()]

    # Réduire les lignes vides répétées
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def clean_documents(documents):

    cleaned_documents = []

    for doc in documents:

        cleaned_content = clean_text(doc.page_content)

        if cleaned_content:
            cleaned_documents.append(
                Document(
                    page_content=cleaned_content,
                    metadata=doc.metadata.copy()
                )
            )

    return cleaned_documents

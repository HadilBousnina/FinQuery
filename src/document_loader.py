
from pathlib import Path
from io import BytesIO

import pymupdf
import pytesseract

from PIL import Image
from langchain_community.document_loaders import PyMuPDFLoader

from src.text_cleaner import clean_documents
from src.chunker import split_documents, filter_chunks
from src.storage import save_chunks


# Configuration Tesseract
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_with_ocr(pdf_page):
    """Extrait le texte d'une page PDF avec OCR."""

    pix = pdf_page.get_pixmap(
        matrix=pymupdf.Matrix(2, 2),
        alpha=False
    )

    image = Image.open(BytesIO(pix.tobytes("png")))

    return pytesseract.image_to_string(
        image,
        lang="fra"
    ).strip()


def load_pdf_documents(directory):
    """Charge les PDF et applique OCR aux pages peu lisibles."""

    documents = []
    blank_pages = 0
    ocr_pages = 0

    pdf_files = sorted(Path(directory).glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"Aucun fichier PDF trouvé dans : {directory}"
        )

    for pdf_file in pdf_files:

        loaded_docs = PyMuPDFLoader(str(pdf_file)).load()

        with pymupdf.open(pdf_file) as pdf:

            for i, doc in enumerate(loaded_docs):

                text = doc.page_content.strip()

                # OCR si le texte extrait est insuffisant
                if len(text) < 50:

                    ocr_text = extract_with_ocr(pdf.load_page(i))

                    if len(ocr_text) > len(text):
                        doc.page_content = ocr_text
                        doc.metadata["ocr_used"] = True
                        ocr_pages += 1
                    else:
                        doc.metadata["ocr_used"] = False

                else:
                    doc.metadata["ocr_used"] = False

                # Ignorer les pages vides
                if not doc.page_content.strip():
                    blank_pages += 1
                    continue

                documents.append(doc)

        print(f"✓ {pdf_file.name} : {len(loaded_docs)} pages")

    print("\n--- Résumé du chargement ---")
    print(f"Pages récupérées par OCR : {ocr_pages}")
    print(f"Pages vides ignorées : {blank_pages}")
    print(f"Pages conservées : {len(documents)}")

    return documents


def prepare_chunks(directory):
    """Exécute le pipeline de préparation des documents."""

    # 1. Chargement et OCR
    documents = load_pdf_documents(directory)

    # 2. Nettoyage
    cleaned_documents = clean_documents(documents)

    # 3. Chunking
    chunks = split_documents(cleaned_documents)
    chunks = filter_chunks(chunks)

    # 4. Sauvegarde
    save_chunks(chunks)

    print("\n--- Résultat final ---")
    print(f"Documents : {len(cleaned_documents)}")
    print(f"Chunks : {len(chunks)}")

    return chunks


if __name__ == "__main__":
    prepare_chunks("data/raw/public")

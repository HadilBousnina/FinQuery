
from src.storage import load_chunks

chunks = load_chunks()

for chunk in chunks:
    text = chunk.page_content

    if "22 291" in text or "22 291MD" in text:
        print("\n========== MATCH ==========")
        print("PDF:", chunk.metadata.get("source"))
        print("PDF page index:", chunk.metadata.get("page"))
        print("Printed page may differ from PDF index.")
        print("OCR used:", chunk.metadata.get("ocr_used"))
        print("Content:")
        print(text[:1000])

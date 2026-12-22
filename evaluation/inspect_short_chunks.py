
from src.storage import load_chunks


chunks = load_chunks()

short_chunks = [
    chunk for chunk in chunks
    if len(chunk.page_content.strip()) < 100
]

print(f"\nChunks courts : {len(short_chunks)}")
print(f"Total chunks : {len(chunks)}")

for chunk in short_chunks[:15]:

    print("\n" + "=" * 50)
    print("SOURCE :", chunk.metadata.get("source"))
    print("PAGE :", chunk.metadata.get("page"))
    print("TAILLE :", len(chunk.page_content))
    print("CONTENU :", repr(chunk.page_content))

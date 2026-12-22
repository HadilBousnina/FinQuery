
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re

def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True
    )

    chunks = text_splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = index

    return chunks

def filter_chunks(chunks, min_length=30):
    """Élimine les chunks trop courts et peu informatifs."""
    
    filtered_chunks = []
    for chunk in chunks:
        text = chunk.page_content.strip()
        
        # Éliminer les contenus très courts
        if len(text) < min_length:
            continue
        
        # Vérifier la présence de lettres
        letters = re.findall(r"[A-Za-zÀ-ÿ]", text)
        
        if len(letters) < 10:
            continue
        
        filtered_chunks.append(chunk)
        
    return filtered_chunks

import pickle
from pathlib import Path


def save_chunks(chunks, file_path="data/processed/chunks.pkl"):
    """Sauvegarde les chunks dans un fichier pickle."""

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "wb") as file:
        pickle.dump(chunks, file)

    print(f"{len(chunks)} chunks sauvegardés dans {path}")


def load_chunks(file_path="data/processed/chunks.pkl"):
    """Charge les chunks sauvegardés."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Fichier introuvable : {path}. "
            "Exécute d'abord le pipeline de préparation."
        )

    with open(path, "rb") as file:
        chunks = pickle.load(file)

    print(f"{len(chunks)} chunks chargés depuis {path}")

    return chunks

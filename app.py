
import streamlit as st
from src.generator import generate_answer


# =========================
# CONFIGURATION
# =========================

st.set_page_config(
    page_title="Financial RAG",
    page_icon="🏦",
    layout="wide"
)


# =========================
# STYLE
# =========================

st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    .main-title {
        font-size: 38px;
        font-weight: 700;
        color: #17365D;
    }

    .subtitle {
        color: #64748b;
        font-size: 16px;
    }

    .answer-box {
        background-color: white;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-top: 15px;
    }

    .source-box {
        background-color: white;
        padding: 16px;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)


# =========================
# HEADER
# =========================

st.markdown(
    '<div class="main-title">🏦 Financial RAG</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Financial Document Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# =========================
# SIDEBAR
# =========================

with st.sidebar:
    st.title("Financial RAG")

    st.markdown("### À propos")

    st.write(
        "Assistant intelligent permettant "
        "d'interroger des rapports et états financiers "
        "à l'aide du Retrieval-Augmented Generation."
    )

    st.divider()

    st.markdown("### Technologies")

    st.write("- LangChain")
    st.write("- ChromaDB")
    st.write("- Multilingual E5")
    st.write("- BGE Reranker")
    st.write("- Gemma 3 4B")
    st.write("- Tesseract OCR")

    st.divider()

    if st.button("Nouvelle conversation"):
        st.session_state.answer = None
        st.session_state.question = ""
        st.rerun()


# =========================
# QUESTION
# =========================

st.markdown("## Votre assistant financier")

st.write(
    "Posez une question en français, en anglais ou en arabe "
    "sur les documents financiers disponibles."
)

question = st.text_area(
    "Votre question",
    placeholder="Exemple : Quel est le montant des dépôts de la clientèle de la BIAT en 2025 ?",
    height=100
)

if st.button("Analyser", type="primary", use_container_width=True):

    if not question.strip():
        st.warning("Veuillez saisir une question.")

    else:
        with st.spinner(
            "Analyse des documents et génération de la réponse..."
        ):
            try:
                result = generate_answer(question)

                st.session_state.answer = result
                st.session_state.question = question

            except Exception as e:
                st.error(f"Une erreur est survenue : {e}")


# =========================
# ANSWER
# =========================

if st.session_state.get("answer"):

    result = st.session_state.answer

    st.divider()

    st.markdown("## Réponse")

    st.markdown(
        f"""
        <div class="answer-box">
            {result["answer"]}
        </div>
        """,
        unsafe_allow_html=True
    )

    # =========================
    # SOURCES
    # =========================

    st.markdown("## Sources documentaires")

    for source in result["sources"]:

        with st.expander(
            f'{source["source_id"]} — '
            f'{source["file"].split("/")[-1].split(chr(92))[-1]}'
        ):

            st.write(f'**Page PDF :** {source["page"]}')

            st.write("**Extrait :**")

            st.write(source["content"])

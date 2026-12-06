from pathlib import Path
from urllib.parse import quote
from textwrap import dedent

import requests
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000"

FRONTEND_DIR = Path(__file__).resolve().parent
LOGO_PATH = FRONTEND_DIR / "assets" / "logo_cnps.png"


st.set_page_config(
    page_title="Assistant CNPS",
    page_icon=(
        str(LOGO_PATH)
        if LOGO_PATH.exists()
        else "💬"
    ),
    layout="centered",
)


# ============================================================
# STYLE GRAPHIQUE CNPS
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --cnps-blue: #063F87;
        --cnps-dark-blue: #032F66;
        --cnps-orange: #F58220;
        --cnps-green: #00A651;
        --cnps-background: #F5F7FA;
        --cnps-white: #FFFFFF;
        --cnps-text: #17233C;
        --cnps-muted: #607086;
        --cnps-border: #D9E2EF;
    }

    /* Page principale */
    .stApp {
        background-color: var(--cnps-background);
        color: var(--cnps-text);
    }

    /* Conteneur central */
    .block-container {
        max-width: 1050px;
        padding-top: 2rem;
        padding-bottom: 7rem;
    }

    /* Barre latérale */
    [data-testid="stSidebar"] {
        background-color: var(--cnps-white);
        border-right: 3px solid var(--cnps-blue);
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--cnps-blue);
    }

    /* Titres */
    h1, h2, h3 {
        color: var(--cnps-blue);
    }

    /* En-tête personnalisé */
    .cnps-header {
        background-color: var(--cnps-white);
        border-radius: 14px;
        padding: 20px 24px;
        margin-bottom: 20px;
        border: 1px solid var(--cnps-border);
        border-top: 6px solid var(--cnps-blue);
        box-shadow: 0 4px 15px rgba(6, 63, 135, 0.08);
    }

    .cnps-title {
        color: var(--cnps-blue);
        font-size: 2rem;
        font-weight: 750;
        margin: 0;
    }

    .cnps-subtitle {
        color: var(--cnps-muted);
        font-size: 1rem;
        line-height: 1.6;
        margin-top: 7px;
        margin-bottom: 0;
    }

    /* Barre tricolore de la CNPS */
    .cnps-color-line {
        display: flex;
        width: 100%;
        height: 7px;
        overflow: hidden;
        border-radius: 10px;
        margin-top: 18px;
    }

    .cnps-color-blue {
        width: 60%;
        background-color: var(--cnps-blue);
    }

    .cnps-color-orange {
        width: 25%;
        background-color: var(--cnps-orange);
    }

    .cnps-color-green {
        width: 15%;
        background-color: var(--cnps-green);
    }

    /* Boutons classiques */
    .stButton > button {
        min-height: 42px;
        background-color: var(--cnps-blue);
        color: var(--cnps-white);
        border: 1px solid var(--cnps-blue);
        border-radius: 8px;
        font-weight: 600;
        transition:
            background-color 0.2s ease,
            border-color 0.2s ease,
            transform 0.2s ease;
    }

    .stButton > button:hover {
        background-color: var(--cnps-orange);
        color: var(--cnps-white);
        border-color: var(--cnps-orange);
        transform: translateY(-1px);
    }

    .stButton > button:focus {
        color: var(--cnps-white);
        border-color: var(--cnps-orange);
        box-shadow: 0 0 0 2px rgba(245, 130, 32, 0.25);
    }

    /* Enregistreur audio */
    [data-testid="stAudioInput"] {
        background-color: var(--cnps-white);
        border: 2px solid var(--cnps-orange);
        border-radius: 12px;
        padding: 10px;
    }

    /* Lecteur audio */
    [data-testid="stAudio"] {
        background-color: var(--cnps-white);
        border-radius: 12px;
    }

    /* Messages du chat */
    [data-testid="stChatMessage"] {
        background-color: var(--cnps-white);
        border: 1px solid var(--cnps-border);
        border-left: 5px solid var(--cnps-blue);
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 12px;
        box-shadow: 0 3px 10px rgba(6, 63, 135, 0.06);
    }

    /* Zone de saisie */
    [data-testid="stChatInput"] {
        border: 1px solid var(--cnps-blue);
        border-radius: 12px;
        background-color: var(--cnps-white);
    }

    [data-testid="stChatInput"] textarea {
        color: var(--cnps-text);
    }

    /* Bouton d'envoi du chat */
    [data-testid="stChatInputSubmitButton"] {
        color: var(--cnps-blue);
    }

    /* Sources */
    [data-testid="stExpander"] {
        background-color: var(--cnps-white);
        border: 1px solid var(--cnps-border);
        border-radius: 10px;
        overflow: hidden;
    }

    /* Champs de formulaire */
    [data-testid="stTextInput"] input {
        border: 1px solid var(--cnps-border);
        border-radius: 8px;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: var(--cnps-blue);
        box-shadow: 0 0 0 1px var(--cnps-blue);
    }

    /* Séparateurs */
    hr {
        border-color: var(--cnps-border);
    }

    /* Liens */
    a {
        color: var(--cnps-blue) !important;
    }

    /* Carte de la section vocale */
    .voice-section {
        background-color: var(--cnps-white);
        border: 1px solid var(--cnps-border);
        border-left: 5px solid var(--cnps-orange);
        border-radius: 12px;
        padding: 16px 20px 4px 20px;
        margin-top: 22px;
        margin-bottom: 16px;
    }

    .voice-title {
        color: var(--cnps-blue);
        font-size: 1.25rem;
        font-weight: 700;
        margin: 0;
    }

    .voice-description {
        color: var(--cnps-muted);
        margin-top: 5px;
    }

    /* Petit pied de page */
    .cnps-footer {
        color: var(--cnps-muted);
        text-align: center;
        font-size: 0.82rem;
        margin-top: 35px;
        padding-top: 15px;
        border-top: 1px solid var(--cnps-border);
    }
    
    /* Texte et libellés de la barre latérale */
[data-testid="stSidebar"] {
    color: #17233C;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #17233C;
}

[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    color: #17233C !important;
}

/* Texte des champs */
[data-testid="stSidebar"] input {
    color: #FFFFFF !important;
}

/* Valeur du curseur */
[data-testid="stSidebar"] [data-testid="stSlider"] {
    color: #063F87;
}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# COMMUNICATION AVEC L'API
# ============================================================

def check_api() -> bool:
    """Vérifie que le serveur FastAPI est accessible."""

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5,
        )

        return response.status_code == 200

    except requests.RequestException:
        return False


def ask_api(
    question: str,
    top_k: int,
) -> dict:
    """Envoie une question écrite au backend."""

    response = requests.post(
        f"{API_URL}/question-answer",
        json={
            "question": question,
            "top_k": top_k,
        },
        timeout=300,
    )

    response.raise_for_status()

    return response.json()

def download_document_api(filename: str) -> bytes:
    encoded_filename = quote(
        filename,
        safe="",
    )

    response = requests.get(
        f"{API_URL}/documents/{encoded_filename}",
        timeout=60,
    )

    response.raise_for_status()

    return response.content

def transcribe_api(audio_file) -> dict:
    """Envoie un audio au service de transcription."""

    files = {
        "file": (
            audio_file.name or "question.wav",
            audio_file.getvalue(),
            audio_file.type or "audio/wav",
        )
    }

    response = requests.post(
        f"{API_URL}/transcription",
        files=files,
        timeout=300,
    )

    response.raise_for_status()

    return response.json()


def ask_voice_api(
    audio_file,
    top_k: int,
) -> dict:
    """Transcrit l'audio puis interroge le système RAG."""

    files = {
        "file": (
            audio_file.name or "question.wav",
            audio_file.getvalue(),
            audio_file.type or "audio/wav",
        )
    }

    data = {
        "top_k": str(top_k),
    }

    response = requests.post(
        f"{API_URL}/voice-question-answer",
        files=files,
        data=data,
        timeout=300,
    )

    response.raise_for_status()

    return response.json()


def ingest_document(
    uploaded_file,
    title: str,
) -> dict:
    """Envoie un document PDF vers le backend."""

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            "application/pdf",
        )
    }

    data = {
        "title": title,
    }

    response = requests.post(
        f"{API_URL}/ingestion",
        files=files,
        data=data,
        timeout=300,
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# FONCTIONS D'AFFICHAGE
# ============================================================

def display_sources(
    sources: list[dict],
    key_prefix: str,
) -> None:
    if not sources:
        return

    with st.expander("Voir les sources"):
        for index, source in enumerate(
            sources,
            start=1,
        ):
            title = source.get(
                "title",
                "Document inconnu",
            )

            filename = source.get(
                "source",
                "",
            )

            page = source.get(
                "page",
                "?",
            )

            st.markdown(
                f"""
**Source {index}**

- Document : {title}
- Fichier : `{filename or "Inconnu"}`
- Page : {page}
"""
            )

            if filename:
                try:
                    pdf_content = download_document_api(
                        filename
                    )

                    st.download_button(
                        label="Télécharger le PDF",
                        data=pdf_content,
                        file_name=filename,
                        mime="application/pdf",
                        key=(
                            f"{key_prefix}-"
                            f"{index}-"
                            f"{filename}"
                        ),
                        use_container_width=True,
                    )

                except requests.RequestException:
                    st.warning(
                        "Le document source ne peut pas "
                        "être téléchargé actuellement."
                    )


def display_api_error(error: requests.RequestException) -> None:
    """Affiche une erreur retournée par l'API."""

    if error.response is not None:
        try:
            detail = error.response.json().get(
                "detail",
                str(error),
            )
        except ValueError:
            detail = str(error)
    else:
        detail = str(error)

    st.error(f"Erreur de communication avec l’API : {detail}")


# ============================================================
# ÉTAT DE LA CONVERSATION
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# BARRE LATÉRALE
# ============================================================

with st.sidebar:
    if LOGO_PATH.exists():
        st.image(
            str(LOGO_PATH),
            width=230,
        )
    else:
        st.warning(
            "Logo introuvable : "
            "frontend/assets/logo_cnps.png"
        )

    st.header("Paramètres")

    top_k = st.slider(
        "Nombre de résultats recherchés",
        min_value=1,
        max_value=10,
        value=5,
    )

    st.divider()

    st.subheader("Ajouter un document")

    document_title = st.text_input(
        "Titre du document",
        placeholder="Exemple : Assurance vieillesse",
    )

    uploaded_file = st.file_uploader(
        "Sélectionner un fichier PDF",
        type=["pdf"],
    )

    if st.button(
        "Ajouter à la base documentaire",
        use_container_width=True,
    ):
        if uploaded_file is None:
            st.warning(
                "Veuillez sélectionner un fichier PDF."
            )

        elif not document_title.strip():
            st.warning(
                "Veuillez saisir le titre du document."
            )

        elif not check_api():
            st.error(
                "FastAPI n'est pas accessible. "
                "Vérifiez que le serveur est démarré."
            )

        else:
            try:
                with st.spinner(
                    "Extraction et enregistrement "
                    "du document..."
                ):
                    result = ingest_document(
                        uploaded_file,
                        document_title.strip(),
                    )

                st.success(
                    "Document ajouté avec succès."
                )

                st.write(
                    "Pages extraites : "
                    f"{result.get('pages', 0)}"
                )

                st.write(
                    "Chunks ajoutés : "
                    f"{result.get('chunks_added', 0)}"
                )

                st.write(
                    "Total des chunks : "
                    f"{result.get('total_chunks', 0)}"
                )

            except requests.Timeout:
                st.error(
                    "L'ajout du document a pris trop de temps."
                )

            except requests.RequestException as error:
                display_api_error(error)

    st.divider()

    if st.button(
        "Effacer la conversation",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.rerun()


# ============================================================
# EN-TÊTE PRINCIPAL
# ============================================================

st.markdown(
    dedent(
        """
        <div class="cnps-header">
        <p class="cnps-title">Assistant virtuel CNPS</p>
        <p class="cnps-subtitle">
        Posez vos questions sur les démarches et services
        de la CNPS de Côte d'Ivoire.
        </p>
        <div class="cnps-color-line">
        <div class="cnps-color-blue"></div>
        <div class="cnps-color-orange"></div>
        <div class="cnps-color-green"></div>
        </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)


# ============================================================
# ÉTAT DU SERVICE
# ============================================================

api_available = check_api()

if api_available:
    st.success(
        "Service disponible",
        icon="✅",
    )
else:
    st.error(
        "Le serveur FastAPI n'est pas accessible.",
        icon="🚨",
    )


# ============================================================
# QUESTION VOCALE
# ============================================================

st.markdown(
    dedent(
        """
        <div class="voice-section">
        <p class="voice-title">Question vocale</p>
        <p class="voice-description">
        Enregistrez votre question, puis envoyez-la à l'assistant.
        </p>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

audio_question = st.audio_input(
    "Enregistrez votre question"
)

if audio_question is not None:
    st.success("Enregistrement terminé.")

    # st.audio_input contient déjà un lecteur.
    # Ce second lecteur est donc facultatif.
    st.audio(
        audio_question,
        format=audio_question.type or "audio/wav",
    )

    if st.button(
        "Envoyer la question vocale",
        type="primary",
        use_container_width=True,
    ):
        if not check_api():
            st.error(
                "FastAPI n'est pas accessible. "
                "Démarrez le backend."
            )

        else:
            try:
                with st.spinner(
                    "Transcription et recherche dans "
                    "les documents CNPS..."
                ):
                    result = ask_voice_api(
                        audio_question,
                        top_k,
                    )

                transcription = result.get(
                    "transcription",
                    "",
                ).strip()

                answer = result.get(
                    "answer",
                    "Aucune réponse reçue.",
                )

                sources = result.get(
                    "sources",
                    [],
                )

                if not transcription:
                    st.warning(
                        "Aucun texte n'a été reconnu "
                        "dans l'enregistrement."
                    )

                else:
                    st.session_state.messages.append(
                        {
                            "role": "user",
                            "content": transcription,
                        }
                    )

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "sources": sources,
                        }
                    )

                    st.success(
                        "Question vocale traitée avec succès."
                    )

                    st.rerun()

            except requests.Timeout:
                st.error(
                    "Le traitement vocal a pris trop de temps. "
                    "Veuillez réessayer."
                )

            except requests.RequestException as error:
                display_api_error(error)


# ============================================================
# HISTORIQUE DE LA CONVERSATION
# ============================================================

for message_index, message in enumerate(
    st.session_state.messages
):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant":
            display_sources(
                message.get("sources", []),
                key_prefix=(
                    f"history-{message_index}"
                ),
            )


# ============================================================
# QUESTION ÉCRITE
# ============================================================

question = st.chat_input(
    "Écrivez votre question ici..."
)

if question:
    clean_question = question.strip()

    if clean_question:
        st.session_state.messages.append(
            {
                "role": "user",
                "content": clean_question,
            }
        )

        with st.chat_message("user"):
            st.markdown(clean_question)

        with st.chat_message("assistant"):
            if not check_api():
                answer = (
                    "Le serveur FastAPI n'est pas accessible. "
                    "Veuillez le démarrer avant de poser "
                    "une question."
                )

                sources = []

                st.error(answer)

            else:
                try:
                    with st.spinner(
                        "Recherche dans les documents CNPS..."
                    ):
                        result = ask_api(
                            clean_question,
                            top_k,
                        )

                    answer = result.get(
                        "answer",
                        "Aucune réponse reçue.",
                    )

                    sources = result.get(
                        "sources",
                        [],
                    )

                    st.markdown(answer)

                    display_sources(
                        sources,
                        key_prefix=(
                            f"current-{len(st.session_state.messages)}"
                        ),
                    )

                except requests.Timeout:
                    answer = (
                        "Le serveur a mis trop de temps "
                        "à répondre. Veuillez réessayer."
                    )

                    sources = []

                    st.error(answer)

                except requests.RequestException as error:
                    answer = (
                        "Une erreur est survenue pendant "
                        "la communication avec l'API."
                    )

                    sources = []

                    display_api_error(error)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
                "sources": sources,
            }
        )


# ============================================================
# PIED DE PAGE
# ============================================================

st.markdown(
    """
    <div class="cnps-footer">
        Assistant conversationnel — CNPS Côte d'Ivoire
    </div>
    """,
    unsafe_allow_html=True,
)
# Assistant conversationnel multimodal — CNPS

Prototype documentaire en français permettant de poser des questions écrites ou vocales sur les démarches de la CNPS de Côte d'Ivoire. Les réponses sont produites à partir des PDF ajoutés à la base documentaire, avec affichage des références et téléchargement des documents sources.

Ce projet académique est un prototype indépendant ; il ne constitue pas un service officiel de la CNPS.

## Fonctionnalités

- Questions écrites et historique de conversation pendant la session Streamlit.
- Enregistrement d'une question vocale, transcription en français et recherche documentaire.
- Import de PDF textuels depuis l'interface.
- Recherche sémantique et reclassement combinant pertinence sémantique et mots-clés.
- Réponse fondée sur une page documentaire sélectionnée.
- Affichage des sources et téléchargement du PDF complet.
- Vérification du sujet avant la recherche et message d'absence d'information.

L'accueil guidé par questions n'est pas implémenté dans cette version.

## Architecture

Le navigateur affiche l'interface Streamlit, qui appelle l'API FastAPI. Le backend recherche dans ChromaDB, récupère le texte de la page PDF et interroge Llama via Ollama. Pour une question vocale, Whisper transcrit d'abord l'enregistrement avant le même traitement documentaire.

| Composant | Technologie / configuration |
| --- | --- |
| Interface | Streamlit, Requests |
| API | FastAPI, Uvicorn |
| Modèle de réponse et de classification | `llama3.1:8b` avec Ollama |
| Embeddings | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, CPU, normalisés |
| Index vectoriel | ChromaDB, collection `cnps_documents_cosine_v2` |
| Extraction PDF | PyMuPDF |
| Découpage | 700 caractères, recouvrement de 100 caractères |
| Reclassement | score sémantique + 0,5 × recouvrement lexical |
| Reconnaissance vocale | `openai/whisper-small`, CPU, français |

## Structure

```text
assistant-cnps/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── rag_service.py
│   └── speech_service.py
├── frontend/
│   ├── app.py
│   └── assets/logo_cnps.png
├── .streamlit/config.toml       # si présent : thème visuel
├── data/                       # PDF locaux, exclus de Git
├── vector_store/chroma/        # index local, exclu de Git
├── requirements.txt
└── README.md
```

Des scripts d'ingestion en lot et d'analyse du corpus peuvent compléter cette structure s'ils sont présents dans le dépôt.

## Installation sous Windows / PowerShell

Prérequis : Python 3.13, Git et Ollama installés. Une connexion Internet est nécessaire pour installer les dépendances et télécharger les modèles. Les performances dépendent du processeur, de la mémoire et de l'accélération disponible pour Ollama.

1. Récupérer le dépôt avec le bouton **Code** de GitHub (clonage ou téléchargement ZIP), puis ouvrir un terminal dans son dossier.
2. Créer un environnement propre et installer les dépendances :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

3. Démarrer Ollama, puis télécharger le modèle :

```powershell
ollama pull llama3.1:8b
```

Le modèle d'embeddings est téléchargé au premier démarrage du backend. Whisper est chargé et téléchargé à la première transcription. Les fichiers des modèles ne sont pas inclus dans ce dépôt. Aucun abonnement à une API de génération n'est nécessaire pour cette configuration locale.

## Lancement

Depuis la racine du projet, lancer le backend dans un premier terminal :

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Attendre `Application startup complete`, puis lancer le frontend dans un deuxième terminal :

```powershell
.\.venv\Scripts\python.exe -m streamlit run frontend\app.py
```

- Interface : http://localhost:8501
- Documentation de l'API : http://127.0.0.1:8000/docs
- Vérification du serveur : http://127.0.0.1:8000/health

Le frontend utilise `API_URL = "http://127.0.0.1:8000"` dans `frontend/app.py`. Cette adresse correspond à une installation locale. Le contrôle `/health` vérifie l'accès à l'API, sans garantir la disponibilité du modèle ni la présence de documents.

## Ajouter des documents après une nouvelle installation

Les PDF et la base vectorielle ne sont pas distribués avec le code. Sans ingestion, l'assistant ne dispose d'aucune base documentaire.

1. Obtenir des PDF officiels CNPS, par exemple depuis https://www.cnps.ci/services-en-ligne/formulaires-telechargeables/.
2. Dans l'interface, saisir un titre et sélectionner un PDF.
3. Cliquer sur **Ajouter à la base documentaire** et attendre la confirmation.
4. Poser une question correspondant au document ajouté et vérifier la source.

L'import manuel accepte les PDF jusqu'à 20 Mo et leur attribue par défaut la catégorie `Non classé` et la sous-catégorie `Général`. Les PDF scannés doivent subir un OCR préalable : le code ne réalise pas l'OCR automatiquement. Le format Word n'est pas accepté.

Copier des PDF dans `data` ne les indexe pas automatiquement. Si un script d'ingestion en lot est utilisé, consulter son comportement avant exécution : il peut reconstruire la collection et supprimer les anciens chunks.

Conserver les PDF dans `data` après ingestion : ils servent à récupérer les pages complètes et à proposer les téléchargements. Si un fichier est renommé, mettre à jour son indexation ; les anciennes conversations peuvent conserver l'ancien nom de source.

## API

| Méthode | Route | Usage |
| --- | --- | --- |
| GET | `/` | Informations sur l'API |
| GET | `/health` | Disponibilité de l'API |
| GET | `/documents/{filename}` | Télécharger un PDF présent dans `data` |
| POST | `/retrieval` | Recherche seule : JSON `question`, `top_k` |
| POST | `/question-answer` | Réponse documentaire : JSON `question`, `top_k` |
| POST | `/ingestion` | Import multipart : `title`, `file` |
| POST | `/transcription` | Transcription multipart : `file` |
| POST | `/voice-question-answer` | Question vocale multipart : `file`, `top_k` |

`top_k` est compris entre 1 et 10. Les enregistrements sont limités à 10 Mo et leur durée à 0,3–60 secondes. Privilégier les enregistrements WAV issus de l'interface ; les types MIME acceptés par l'API ne garantissent pas que SoundFile sache décoder tous les formats annoncés. Le traitement des enregistrements dépassant 30 secondes est à vérifier avec la version installée de Transformers.

## Limites et dépannage

- La génération peut être lente sur CPU. Deux appels au modèle sont effectués pour une question acceptée : classification du sujet, puis réponse documentaire. Le frontend attend jusqu'à 300 secondes pour ces requêtes.
- La sélection d'une seule page peut omettre des informations réparties sur plusieurs pages. Vérifier les réponses dans les documents cités.
- La classification du sujet et la génération peuvent se tromper ; le prompt ne garantit pas l'absence d'erreurs.
- L'extraction de tableaux et les résultats d'OCR peuvent altérer le texte.
- Si le backend est inaccessible, vérifier son terminal et son démarrage sur le port 8000.
- Si la génération échoue, vérifier qu'Ollama est démarré et que `ollama list` contient `llama3.1:8b`.
- Si un téléchargement échoue, vérifier que le fichier indiqué dans la source existe sous ce nom dans `data`.
- L'envoi vocal doit être testé séparément après installation ; il charge un modèle supplémentaire.

## Publication et données

Ce dépôt partage le code ; GitHub n'héberge pas à lui seul les services Python et Ollama. La configuration reçue ne comporte pas d'authentification et permet l'import de documents : ajouter les contrôles d'accès nécessaires avant de l'exposer publiquement.

Ne pas committer les environnements virtuels, clés API, fichiers `.env`, secrets Streamlit, données personnelles ou documents remplis par des assurés. Les droits sur les documents et le logo restent ceux de leurs titulaires.

Le fichier `requirements.txt` conserve les versions de l'environnement fourni. La procédure de ce README n'a pas été exécutée dans un nouvel environnement Windows lors de sa rédaction ; effectuer un essai complet avant de présenter le dépôt comme reproductible.

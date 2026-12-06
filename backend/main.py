from pathlib import Path

from fastapi import (
    FastAPI,
    File,
    Form,
    HTTPException,
    UploadFile
)
from pydantic import BaseModel, Field

from backend.rag_service import (
    DATA_DIR,
    answer_question,
    ingest_pdf,
    retrieve_chunks
)

from backend.speech_service import transcribe_audio
from fastapi.responses import FileResponse


app = FastAPI(
    title="Assistant CNPS API",
    description="API RAG pour l'assistant conversationnel de la CNPS",
    version="1.0.0"
)


class RetrievalRequest(BaseModel):
    question: str = Field(min_length=3)
    top_k: int = Field(default=5, ge=1, le=10)


@app.get("/")
def root():
    return {
        "message": "Assistant CNPS API",
        "status": "ok"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/documents/{filename}")
def download_document(filename: str):
    safe_filename = Path(filename).name

    if safe_filename != filename:
        raise HTTPException(
            status_code=400,
            detail="Nom de fichier invalide.",
        )

    document_path = DATA_DIR / safe_filename

    if not document_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document introuvable.",
        )

    if document_path.suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Seuls les fichiers PDF peuvent être téléchargés.",
        )

    return FileResponse(
        path=document_path,
        media_type="application/pdf",
        filename=safe_filename,
    )

@app.post("/retrieval")
def retrieval(request: RetrievalRequest):
    results = retrieve_chunks(
        question=request.question,
        top_k=request.top_k
    )

    return {
        "question": request.question,
        "top_k": request.top_k,
        "count": len(results),
        "results": results
    }
    

class QuestionAnswerRequest(BaseModel):
    question: str = Field(min_length=3)
    top_k: int = Field(default=5, ge=1, le=10)
    
@app.post("/question-answer")
def question_answer(request: QuestionAnswerRequest):
    result = answer_question(
        question=request.question,
        top_k=request.top_k
    )

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }
    
    
@app.post("/ingestion")
async def ingestion(
    title: str = Form(...),
    file: UploadFile = File(...)
):
    filename = Path(file.filename or "").name

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Le fichier doit avoir un nom."
        )

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Seuls les fichiers PDF sont acceptés."
        )

    clean_title = title.strip()

    if not clean_title:
        raise HTTPException(
            status_code=400,
            detail="Le titre du document est obligatoire."
        )

    content = await file.read()
    await file.close()

    # Limite de 20 Mo
    if len(content) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Le fichier dépasse la limite de 20 Mo."
        )

    if not content.startswith(b"%PDF"):
        raise HTTPException(
            status_code=400,
            detail="Le fichier envoyé n'est pas un PDF valide."
        )

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    destination = DATA_DIR / filename
    destination.write_bytes(content)

    try:
        result = ingest_pdf(
            pdf_path=destination,
            title=clean_title
        )
    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Échec de l'ingestion : {error}"
        ) from error

    return {
        "status": "success",
        **result
    }

@app.post("/transcription")
async def transcription(
    file: UploadFile = File(...),
):
    content_type = file.content_type or ""

    accepted_types = {
        "audio/wav",
        "audio/x-wav",
        "audio/webm",
        "audio/mpeg",
        "audio/mp4",
    }

    if content_type not in accepted_types:
        raise HTTPException(
            status_code=400,
            detail=(
                "Format audio non accepté : "
                f"{content_type or 'inconnu'}"
            ),
        )

    content = await file.read()
    await file.close()

    # Limite de 10 Mo
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Le fichier audio dépasse la limite de 10 Mo.",
        )

    try:
        text = transcribe_audio(content)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Échec de la transcription : {error}",
        ) from error

    return {
        "status": "success",
        "transcription": text,
    }
    
@app.post("/voice-question-answer")
async def voice_question_answer(
    file: UploadFile = File(...),
    top_k: int = Form(default=5),
):
    if top_k < 1 or top_k > 10:
        raise HTTPException(
            status_code=400,
            detail="top_k doit être compris entre 1 et 10.",
        )

    content_type = file.content_type or ""

    accepted_types = {
        "audio/wav",
        "audio/x-wav",
        "audio/webm",
        "audio/mpeg",
        "audio/mp4",
    }

    if content_type not in accepted_types:
        raise HTTPException(
            status_code=400,
            detail=(
                "Format audio non accepté : "
                f"{content_type or 'inconnu'}"
            ),
        )

    content = await file.read()
    await file.close()

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Le fichier audio dépasse la limite de 10 Mo.",
        )

    try:
        transcription = transcribe_audio(content)

        result = answer_question(
            question=transcription,
            top_k=top_k,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Échec du traitement vocal : {error}",
        ) from error

    return {
        "transcription": transcription,
        "answer": result["answer"],
        "sources": result["sources"],
    }
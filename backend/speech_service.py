from functools import lru_cache
from io import BytesIO

import numpy as np
import soundfile as sf
from transformers import pipeline


WHISPER_MODEL = "openai/whisper-small"


@lru_cache(maxsize=1)
def get_transcriber():
    return pipeline(
        task="automatic-speech-recognition",
        model=WHISPER_MODEL,
        device=-1,
    )


def transcribe_audio(audio_content: bytes) -> str:
    if not audio_content:
        raise ValueError("Le fichier audio est vide.")

    try:
        audio_array, sampling_rate = sf.read(
            BytesIO(audio_content),
            dtype="float32",
        )
    except Exception as error:
        raise ValueError(
            "Le fichier audio ne peut pas être lu."
        ) from error

    if audio_array.size == 0:
        raise ValueError("Le fichier audio ne contient aucun son.")

    # Si l'enregistrement possède plusieurs canaux,
    # par exemple stéréo, on le convertit en mono.
    if audio_array.ndim > 1:
        audio_array = np.mean(
            audio_array,
            axis=1,
        )

    duration = len(audio_array) / sampling_rate

    if duration < 0.3:
        raise ValueError(
            "L'enregistrement est trop court."
        )

    if duration > 60:
        raise ValueError(
            "L'enregistrement ne doit pas dépasser 60 secondes."
        )

    transcriber = get_transcriber()

    result = transcriber(
        {
            "raw": audio_array,
            "sampling_rate": sampling_rate,
        },
        generate_kwargs={
            "language": "fr",
            "task": "transcribe",
        },
    )

    transcription = result.get("text", "").strip()

    if not transcription:
        raise ValueError(
            "Aucune parole n'a été reconnue."
        )

    return transcription
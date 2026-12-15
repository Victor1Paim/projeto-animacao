"""Transcrição com timestamps por palavra e por frase (OpenAI Whisper).

Aceita áudio ou vídeo: vídeos são convertidos para mp3 mono com ffmpeg antes
(a API aceita no máximo 25 MB por arquivo).

Uso:  python -m apis.whisper referencias/video.mp4 output/video.transcricao.json
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def _cliente():
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY vazio no .env")
    return OpenAI()


def _extrair_audio(entrada: Path) -> Path:
    tmp = Path(tempfile.mkdtemp()) / (entrada.stem + ".mp3")
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(entrada),
         "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", str(tmp)],
        check=True,
    )
    return tmp


def transcrever(entrada: str, idioma: str | None = None) -> dict:
    audio = _extrair_audio(Path(entrada))
    with open(audio, "rb") as f:
        resp = _cliente().audio.transcriptions.create(
            model=os.getenv("WHISPER_MODEL", "whisper-1"),
            file=f,
            response_format="verbose_json",
            timestamp_granularities=["word", "segment"],
            **({"language": idioma} if idioma else {}),
        )
    return resp.model_dump()


def checar() -> str:
    _cliente().models.retrieve(os.getenv("WHISPER_MODEL", "whisper-1"))
    return "chave ok, modelo disponível"


if __name__ == "__main__":
    dados = transcrever(sys.argv[1])
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(out)

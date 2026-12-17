"""Voz (TTS) e imagem com Gemini.

Uso:
  python -m apis.gemini voz "Diga com animação: bem-vindos!" output/fala.wav
  python -m apis.gemini imagem "personagem estilo flat, raposa laranja" output/raposa.png [9:16]

O formato da imagem é opcional (1:1, 9:16, 16:9, 3:4, 4:3...). Sem ele, sai 1:1.
"""
import os
import sys
import wave
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


_CLIENTE = None


def _cliente():
    global _CLIENTE
    if _CLIENTE is None:
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("GEMINI_API_KEY vazio no .env")
        _CLIENTE = genai.Client(api_key=key)
    return _CLIENTE


def gerar_voz(texto: str, saida: str, voz: str | None = None) -> Path:
    """O tom, o ritmo e as pausas podem ir no próprio texto (ex.: 'fale devagar, com suspense: ...')."""
    resp = _cliente().models.generate_content(
        model=os.getenv("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts"),
        contents=texto,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(
                        voice_name=voz or os.getenv("GEMINI_TTS_VOICE", "Kore")
                    )
                )
            ),
        ),
    )
    pcm = resp.candidates[0].content.parts[0].inline_data.data
    out = Path(saida)
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:  # PCM 16-bit, 24 kHz, mono
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(pcm)
    return out


def gerar_imagem(prompt: str, saida: str, formato: str | None = None) -> Path:
    config = None
    if formato:
        config = types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(
                aspect_ratio=formato,
                # 1K, 2K ou 4K: só os modelos 3.x aceitam
                **({"image_size": os.getenv("GEMINI_IMAGE_SIZE")} if os.getenv("GEMINI_IMAGE_SIZE") else {}),
            ),
        )
    resp = _cliente().models.generate_content(
        model=os.getenv("GEMINI_IMAGE_MODEL", "gemini-2.5-flash-image"),
        contents=prompt,
        config=config,
    )
    for part in resp.candidates[0].content.parts:
        if part.inline_data:
            out = Path(saida)
            # o modelo pode devolver JPEG mesmo quando a saída pede .png: usa a extensão certa
            ext = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp"}.get(part.inline_data.mime_type)
            if ext and out.suffix.lower() not in ({".jpg", ".jpeg"} if ext == ".jpg" else {ext}):
                out = out.with_suffix(ext)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(part.inline_data.data)
            return out
    raise RuntimeError("O modelo não devolveu imagem: " + (resp.text or ""))


def checar() -> str:
    c = _cliente()
    faltando = [m for m in (os.getenv("GEMINI_TTS_MODEL"), os.getenv("GEMINI_IMAGE_MODEL"))
                if m and not _existe(c, m)]
    return "chave ok" + (f", modelos não encontrados: {faltando}" if faltando else ", modelos de voz e imagem disponíveis")


def _existe(c, modelo: str) -> bool:
    try:
        c.models.get(model=modelo)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    modo, texto, saida = sys.argv[1], sys.argv[2], sys.argv[3]
    extra = sys.argv[4] if len(sys.argv) > 4 else None
    print(gerar_voz(texto, saida) if modo == "voz" else gerar_imagem(texto, saida, extra))

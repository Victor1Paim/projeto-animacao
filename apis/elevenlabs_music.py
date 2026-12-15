"""Trilha sonora com ElevenLabs Music.

Uso:  python -m apis.elevenlabs_music "lo-fi calmo, piano e chuva" 30 output/trilha.mp3
"""
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()
API = "https://api.elevenlabs.io/v1"


def _headers():
    key = os.getenv("ELEVENLABS_API_KEY")
    if not key:
        raise RuntimeError("ELEVENLABS_API_KEY vazio no .env")
    return {"xi-api-key": key}


def gerar_trilha(prompt: str, segundos: float, saida: str) -> Path:
    r = requests.post(
        f"{API}/music",
        headers=_headers(),
        json={"prompt": prompt, "music_length_ms": int(segundos * 1000)},
        timeout=600,
    )
    r.raise_for_status()
    out = Path(saida)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(r.content)
    return out


def checar() -> str:
    r = requests.get(f"{API}/user/subscription", headers=_headers(), timeout=30)
    r.raise_for_status()
    d = r.json()
    return f"plano {d.get('tier')}, {d.get('character_count')}/{d.get('character_limit')} créditos usados"


if __name__ == "__main__":
    prompt, seg, saida = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    print(gerar_trilha(prompt, seg, saida))

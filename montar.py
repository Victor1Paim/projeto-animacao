"""Monta um Short: vídeo (clipes) + voz + trilha + legenda palavra por palavra.

Uso:
  python montar.py --clipes a.mp4 b.mp4 --voz voz.wav --whisper voz_whisper.json \
      --trilha trilha.mp3 --destaque zero,nível --saida final.mp4

- Os clipes são cortados/esticados para cobrir a duração da voz (o último clipe
  congela no fim se faltar imagem).
- Legenda: uma palavra por vez, fonte grossa branca com contorno preto; as palavras
  em --destaque ficam amarelas; entrada com pop 60%->100% em 0,1 s (guia estilo/shorts_historia.md, seção 6).
- Música com ducking pela voz; volume final -14 LUFS; fim em corte seco.
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

W, H = 1080, 1920


def _t(s: float) -> str:
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def legenda_ass(whisper: str, destaque: set[str], saida: Path) -> None:
    palavras = json.load(open(whisper))["words"]
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV
Style: P, DejaVu Sans, 92, &H00FFFFFF, &H00202020, &H80000000, -1, 1, 6, 4, 2, 820

[Events]
Format: Layer, Start, End, Style, Text
"""
    linhas = []
    for i, w in enumerate(palavras):
        fim = palavras[i + 1]["start"] if i + 1 < len(palavras) else w["end"] + 0.4
        txt = w["word"].strip()
        chave = re.sub(r"[^\wà-ú]", "", txt.lower())
        cor = r"{\c&H00D7FF&}" if chave in destaque else ""
        # "pop" de entrada: escala 60% -> 100% em 0,1 s (ref4/ref5)
        pop = r"{\fscx60\fscy60\t(0,100,\fscx100\fscy100)}"
        linhas.append(f"Dialogue: 0,{_t(w['start'])},{_t(max(fim, w['start'] + 0.12))},P,{pop}{cor}{txt}")
    saida.write_text(cab + "\n".join(linhas) + "\n", encoding="utf-8")


def duracao(arq: str) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clipes", nargs="+", required=True)
    ap.add_argument("--voz", required=True)
    ap.add_argument("--whisper", required=True)
    ap.add_argument("--trilha")
    ap.add_argument("--destaque", default="")
    ap.add_argument("--saida", required=True)
    a = ap.parse_args()

    tmp = Path(tempfile.mkdtemp())
    ass = tmp / "leg.ass"
    legenda_ass(a.whisper, {x.strip().lower() for x in a.destaque.split(",") if x}, ass)
    total = duracao(a.voz) + 0.3

    entradas, filtros = [], []
    for i, c in enumerate(a.clipes):
        entradas += ["-i", c]
        filtros.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1[v{i}]")
    n = len(a.clipes)
    filtros.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    filtros.append(f"[vc]tpad=stop_mode=clone:stop_duration={total},trim=0:{total},ass={ass}[v]")

    entradas += ["-i", a.voz]
    iv = n
    if a.trilha:
        entradas += ["-stream_loop", "-1", "-i", a.trilha]
        it = n + 1
        filtros.append(f"[{iv}:a]aresample=48000,asplit=2[voz][sc]")
        filtros.append(f"[{it}:a]aresample=48000,volume=-14dB[mus]")
        filtros.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[musd]")
        filtros.append(f"[voz][musd]amix=inputs=2:duration=first:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1:LRA=11[a]")
    else:
        filtros.append(f"[{iv}:a]aresample=48000,apad,atrim=0:{total},loudnorm=I=-14:TP=-1:LRA=11[a]")

    subprocess.run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(total), a.saida], check=True)
    print(a.saida)


if __name__ == "__main__":
    main()

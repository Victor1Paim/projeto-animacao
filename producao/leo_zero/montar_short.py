"""Monta o Short 01 a partir dos clipes do Muse, da narração em blocos e dos efeitos.

Uso: python3 producao/leo_zero/montar_short.py
Saída: producao/leo_zero/short01.mp4
"""
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = Path("producao/leo_zero")
M, V, S, T = R / "muse", R / "voz", R / "sfx", R / "tmp"
W, H, FPS = 1080, 1920, 30
PAD = 0.2  # respiro depois de cada bloco de voz

# cena: (clipe, [(entrada, saída), ...], efeito)
CENAS = [  # trecho: (entrada, saída[, zoom, centro_x, centro_y]) — zoom = punch-in no mesmo clipe
    ("cena01_v1", [(0.0, 1.3), (4.4, 5.5, 1.3, 0.5, 0.45), (7.6, 8.6), (9.0, 10.0, 1.3, 0.45, 0.4)], None),
    ("cena02_v1", [(0.0, 1.4), (1.6, 2.9, 1.3, 0.5, 0.35), (3.0, 4.0, 2.0, 0.3, 0.7)], None),
    ("cena03_v1", [(0.5, 1.6), (3.0, 4.3, 1.4, 0.5, 0.35)], "clarao"),
    ("cena04_v2", [(0.0, 1.0), (3.0, 4.2), (6.3, 7.9)], "zero"),
    ("cena05_v2", [(0.0, 1.0), (1.0, 2.0, 1.5, 0.45, 0.35), (2.0, 3.0)], "fala"),
    ("cena06_v1", [(3.0, 4.4), (5.0, 6.3, 1.5, 0.5, 0.4), (7.6, 9.4)], None),
    ("cena07_v1", [(0.0, 1.4), (2.0, 3.5, 1.5, 0.35, 0.4), (6.0, 7.4), (8.2, 10.0, 1.4, 0.62, 0.3)], "fala"),
    ("cena08_v1", [(2.0, 3.4), (4.0, 5.4, 1.3, 0.5, 0.3), (6.4, 8.6)], None),
]
# efeitos: (arquivo, cena, segundos dentro da cena, volume)
SFX = [("vento", 0, 0.0, 0.5), ("whoosh", 0, 3.25, 0.8), ("whoosh", 1, -0.15, 0.9), ("moeda", 1, 1.4, 0.8),
       ("impacto", 2, 0.0, 1.0), ("holo", 2, 0.2, 0.5), ("tropeco", 3, 0.7, 0.9), ("whoosh", 3, 1.0, 0.6),
       ("splat", 3, 2.2, 1.0), ("pombo", 3, 2.6, 0.7), ("risadas", 4, 0.0, 0.7), ("porta", 5, 0.3, 1.0),
       ("vento_forte", 5, 3.0, 0.7), ("magia", 6, 0.0, 0.6), ("rachadura", 7, 0.3, 0.9),
       ("bola_fogo", 7, 1.8, 0.9), ("explosao", 7, 4.4, 1.0), ("zumbido", 7, 5.8, 0.4)]


# 0 acompanhando a cabeça: (cena, trecho) -> chaves (t no trecho original, x, y do centro, em 1080x1920)
ZERO = {(3, 1): [(0.0, 785, 631), (0.4, 825, 769), (0.8, 757, 892), (1.2, 720, 923)],
        (3, 2): None}  # None = fixo no céu, à esquerda do pombo


def trilha(chaves, eixo, vel):
    """Expressão ffmpeg com interpolação linear entre as chaves (t do trecho original)."""
    T = f"(t*{vel:.4f})"
    k = chaves
    expr = str(k[-1][eixo])
    for (t0, *a), (t1, *b) in reversed(list(zip(k, k[1:]))):
        v0, v1 = a[eixo - 1], b[eixo - 1]
        expr = f"if(lt({T},{t1}),{v0}+({v1}-{v0})*({T}-{t0})/{t1 - t0},{expr})"
    return expr


def run(c):
    subprocess.run(c, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]))


def png_zero(saida):
    """O "0" ciano de holograma, com brilho, para a Cena 04."""
    im = Image.new("RGBA", (420, 520))
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 380)
    d = ImageDraw.Draw(im)
    d.text((210, 260), "0", font=f, anchor="mm", fill=(0, 0, 0, 0), stroke_width=16, stroke_fill=(60, 230, 255, 255))
    glow = im.filter(ImageFilter.GaussianBlur(28))
    nucleo = Image.new("RGBA", im.size)
    ImageDraw.Draw(nucleo).text((210, 260), "0", font=f, anchor="mm", fill=(0, 0, 0, 0),
                                stroke_width=6, stroke_fill=(215, 250, 255, 255))
    out = Image.alpha_composite(Image.alpha_composite(glow, glow), im)
    out = Image.alpha_composite(out, nucleo.filter(ImageFilter.GaussianBlur(2)))
    out.save(saida)


def main():
    T.mkdir(exist_ok=True)
    png_zero(T / "zero.png")
    vozes = sorted(V.glob("b*.wav"))
    partes, inicio, palavras, t0 = [], [], [], 0.0
    for i, ((clipe, trechos, efeito), voz) in enumerate(zip(CENAS, vozes)):
        alvo = dur(voz) + PAD + (0.15 if i else 0.1)
        bruto = sum(tr[1] - tr[0] for tr in trechos)
        vel = bruto / alvo  # ajusta a duração da cena à fala (com setpts)
        for j, tr in enumerate(trechos):
            a, b, z, cx, cy = (*tr, 1.0, 0.5, 0.5)[:5] if len(tr) == 2 else tr
            seg = T / f"c{i}_{j}.mp4"
            vf = [f"trim={a}:{b}", "setpts=PTS-STARTPTS", f"setpts=PTS/{vel:.4f}", f"fps={FPS}",
                  f"scale={W}:{H}:force_original_aspect_ratio=increase", f"crop={W}:{H}"]
            if z > 1:  # punch-in: aproxima no mesmo clipe para criar close/médio
                zw, zh = int(W * z), int(H * z)
                vf[-1] = (f"crop={W}:{H}:x=min(max({cx}*iw-{W//2}\\,0)\\,iw-{W}):"
                          f"y=min(max({cy}*ih-{H//2}\\,0)\\,ih-{H})")
                vf.insert(-1, f"scale={zw}:{zh}")
            if efeito == "fala" and z > 1:  # tremidinha junto com o punch-in
                vf[-1] = vf[-1].replace(":y=", "+5*sin(t*47):y=") + "+4*sin(t*61)"
            elif efeito == "fala":  # tremidinha de fala (boca aberta já vem do Muse)
                vf[-1] = (f"scale={int(W*1.05)}:{int(H*1.05)},crop={W}:{H}:"
                          f"x=(iw-{W})/2+5*sin(t*47):y=(ih-{H})/2+4*sin(t*61)")
            if efeito == "clarao" and j == 0:
                vf.append("fade=in:st=0:d=0.1:color=white")
            ent = ["-i", str(M / f"{clipe}.mp4")]
            filtro = ",".join(vf)
            if (i, j) in ZERO:
                ent += ["-loop", "1", "-i", str(T / "zero.png")]
                ch = ZERO[(i, j)]
                if ch is None:
                    pos = "x=150+6*sin(t*3):y=170+12*sin(t*2.2)"
                else:
                    pos = f"x='{trilha(ch, 1, vel)}-115':y='{trilha(ch, 2, vel)}-142'"
                filtro = (f"[0:v]{filtro}[v];[1:v]scale=230:-1,format=rgba[z];"
                          f"[v][z]overlay={pos}:shortest=1")
                run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", filtro, "-an",
                     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(seg)])
            else:
                run(["ffmpeg", "-v", "error", "-y", *ent, "-vf", filtro, "-an", "-c:v", "libx264",
                     "-pix_fmt", "yuv420p", "-crf", "18", str(seg)])
            partes.append(seg)
        inicio.append(t0)
        off = t0 + (0.15 if i else 0.1)
        for w in json.load(open(voz.with_suffix(".json")))["words"]:
            palavras.append({"word": w["word"], "start": w["start"] + off, "end": w["end"] + off})
        t0 += alvo
    (T / "lista.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in partes))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(T / "lista.txt"),
         "-c", "copy", str(T / "video.mp4")])
    json.dump({"words": palavras}, open(T / "palavras.json", "w"), ensure_ascii=False)

    # áudio: vozes + efeitos, sem música
    ent, fil, n = [], [], 0
    for i, voz in enumerate(vozes):
        ent += ["-i", str(voz)]
        ms = int((inicio[i] + (0.15 if i else 0.1)) * 1000)
        fil.append(f"[{n}]adelay={ms}|{ms}[a{n}]"); n += 1
    for arq, cena, seg, vol in SFX:
        ent += ["-i", str(S / f"{arq}.mp3")]
        ms = max(0, int((inicio[cena] + seg) * 1000))
        fil.append(f"[{n}]volume={vol},adelay={ms}|{ms}[a{n}]"); n += 1
    fil.append("".join(f"[a{k}]" for k in range(n)) + f"amix={n}:normalize=0[m]")
    run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[m]",
         "-t", f"{t0 + 0.3:.2f}", str(T / "audio.wav")])
    run(["python3", "montar.py", "--clipes", str(T / "video.mp4"), "--voz", str(T / "audio.wav"),
         "--whisper", str(T / "palavras.json"), "--destaque", "zero,sorte,porta,fogo,Leo,Léo",
         "--saida", str(R / "short01.mp4")])
    print("ok", R / "short01.mp4", round(t0, 2), "s")


if __name__ == "__main__":
    main()

"""Monta o Short 01 v2 (pacote mestre v2 do Muse): 30 planos organizados pelas 8 falas.

Uso: python3 producao/leo_zero/montar_v2.py
Saída: producao/leo_zero/short01_v2.mp4

Cada plano: (clipe, entrada, saída, opções). Opções:
  z, cx, cy  punch-in (zoom no mesmo clipe, centro em fração do quadro)
  fala       tremidinha de fala
  clarao     entra com flash branco
  entra      "zoom": zoom-through de 5 quadros com desfoque (transição das referências)
  tremor     tremida de impacto que morre em 0,3 s
  preto      entra saindo do preto (troca de cenário: dia para noite)
  tag        nome de quem fala, em etiqueta no alto (como nas referências)
  zero       chaves [(t desde a entrada, x, y)] do 0 colocado na edição (em 1080x1920)
Só os trechos que cumprem a regra dos números (conferidos quadro a quadro).
"""
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = Path("producao/leo_zero")
M, V, S, T = R / "muse", R / "voz", R / "sfx", R / "tmp2"
W, H, FPS = 1080, 1920, 30
PAD, CAUDA = 0.2, 1.2  # respiro depois de cada fala; sobra no fim para a explosão

BLOCOS = [
    [("cena01_v1", 0.0, 1.3, {}), ("s02_v1", 3.0, 4.6, {"entra": "zoom"}),  # 1. Nesse mundo...
     ("cena01_v1", 9.0, 10.0, {"z": 1.3, "cx": .45, "cy": .4}), ("s03_v1", 2.0, 4.0, {})],
    [("cena02_v1", 0.0, 1.0, {}), ("s05_v2", 0.6, 1.8, {"entra": "zoom"}), ("s06_v1", 1.2, 2.4, {"entra": "zoom"})],  # 2. Quanto maior...
    [("cena03_v1", 0.5, 1.4, {"clarao": 1}), ("s08_v1", 0.6, 1.8, {"clarao": 1, "tremor": 1}),  # 3. Mas o Leo...
     ("s09_v1", 0.5, 1.9, {})],
    [("cena04_v2", 0.0, 0.6, {}), ("s11_v1", 2.8, 3.9, {}), ("s12_v2", 0.5, 1.2, {"tremor": 1}),  # 4. Tudo dava errado
     ("s13_v1", 3.0, 3.8, {})],
    [("s14_v1", 0.3, 1.3, {"entra": "zoom"}), ("s16_v1", 1.0, 1.7, {"entra": "zoom"}),  # 5. E todo mundo... + Téo
     ("s15_v1", 0.8, 1.9, {"fala": 1, "tag": "TÉO", "entra": "zoom"}),
     ("s15_v1", 0.8, 1.7, {"z": 1.35, "cx": .5, "cy": .4, "fala": 1, "tag": "TÉO"})],
    [("s17_v2", 1.0, 2.2, {"preto": 1}), ("cena06_v1", 3.0, 4.0, {}),  # 6. Até que uma noite...
     ("s19_v2", 2.4, 4.2, {"zero": [(0, 365, 749), (0.6, 326, 754), (1.1, 258, 738), (1.6, 222, 754),
                                     (1.8, 210, 760)]}),
     ("s20_v2", 1.0, 2.0, {}), ("cena06_v1", 7.6, 8.6, {})],
    [("s22_v1", 0.4, 1.8, {}), ("cena07_v1", 0.0, 1.4, {"entra": "zoom"}),  # 7. Lá dentro... + guardiã
     ("s24_v1", 1.5, 3.0, {"tag": "GUARDIÃ"}),
     ("cena07_v1", 5.0, 7.0, {"fala": 1, "tag": "GUARDIÃ", "entra": "zoom"}),
     ("cena07_v1", 7.0, 8.5, {"z": 1.45, "cx": .33, "cy": .42, "fala": 1, "tag": "GUARDIÃ"}),
     ("s25_v2", 1.0, 2.5, {"entra": "zoom"}),
     ("cena07_v1", 8.5, 9.8, {"fala": 1, "tag": "GUARDIÃ"})],
    [("s26_v1", 1.5, 3.0, {}), ("cena08_v1", 4.0, 5.8, {"clarao": 1, "tremor": 1}),  # 8. E naquele momento...
     ("s28_v2", 1.5, 3.0, {"z": 1.8, "cx": .62, "cy": .38})],  # punch-in tira o texto "LEO 0" da esquerda
]
# efeitos: (arquivo, bloco, segundos dentro do bloco, volume)
SFX = [("vento", 0, 0.0, 0.5), ("whoosh", 0, 1.2, 0.6), ("whoosh", 0, 3.8, 0.6), ("magia", 0, 4.0, 0.25),
       ("whoosh", 1, -0.1, 0.9), ("moeda", 1, 0.9, 0.8),
       ("impacto", 2, 0.0, 1.0), ("holo", 2, 0.9, 0.7),
       ("tropeco", 3, 0.7, 0.9), ("splat", 3, 1.4, 1.0), ("pombo", 3, 1.9, 0.7),
       ("risadas", 4, 0.1, 0.7),
       ("whoosh", 5, 0.0, 0.5), ("magia", 5, 2.0, 0.5), ("porta", 5, 3.4, 1.0), ("vento_forte", 5, 4.3, 0.6),
       ("magia", 6, 0.0, 0.6), ("holo", 6, 5.8, 0.6),
       ("rachadura", 7, 0.2, 0.9), ("bola_fogo", 7, 1.3, 0.9), ("explosao", 7, 3.1, 1.0),
       ("zumbido", 7, 4.0, 0.35)]
DESTAQUE = "zero,sorte,porta,fogo,Leo,Léo"


def run(c):
    subprocess.run(c, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]))


def png_zero(saida):
    """O "0" ciano de holograma, em neon vazado, para colocar onde o Muse esqueceu."""
    im = Image.new("RGBA", (420, 520))
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 380)
    ImageDraw.Draw(im).text((210, 260), "0", font=f, anchor="mm", fill=(0, 0, 0, 0), stroke_width=16,
                            stroke_fill=(60, 230, 255, 255))
    glow = im.filter(ImageFilter.GaussianBlur(28))
    nuc = Image.new("RGBA", im.size)
    ImageDraw.Draw(nuc).text((210, 260), "0", font=f, anchor="mm", fill=(0, 0, 0, 0), stroke_width=6,
                             stroke_fill=(215, 250, 255, 255))
    out = Image.alpha_composite(Image.alpha_composite(glow, glow), im)
    Image.alpha_composite(out, nuc.filter(ImageFilter.GaussianBlur(2))).save(saida)


def interp(chaves, eixo, vel):
    """Expressão ffmpeg com interpolação linear entre as chaves (t do trecho original)."""
    tt = f"(t*{vel:.4f})"
    expr = str(chaves[-1][eixo])
    for (t0, *a), (t1, *b) in reversed(list(zip(chaves, chaves[1:]))):
        expr = f"if(lt({tt},{t1}),{a[eixo-1]}+({b[eixo-1]}-{a[eixo-1]})*({tt}-{t0})/{t1 - t0},{expr})"
    return expr


def plano(saida, clipe, a, b, op, vel):
    vf = [f"trim={a}:{b}", "setpts=PTS-STARTPTS", f"setpts=PTS/{vel:.4f}", f"fps={FPS}",
          f"scale={W}:{H}:force_original_aspect_ratio=increase"]
    z, jit = op.get("z", 1.0), op.get("fala")
    if z > 1:
        cx, cy = op["cx"], op["cy"]
        x = f"min(max({cx}*iw-{W//2}\\,0)\\,iw-{W})"
        y = f"min(max({cy}*ih-{H//2}\\,0)\\,ih-{H})"
        vf.append(f"scale={int(W*z)}:{int(H*z)}")
    else:
        x, y = f"(iw-{W})/2", f"(ih-{H})/2"
        if jit:
            vf.append(f"scale={int(W*1.05)}:{int(H*1.05)}")
        elif op.get("tremor"):
            vf.append(f"scale={int(W*1.06)}:{int(H*1.06)}")
    if jit:  # tremidinha de fala
        x, y = f"{x}+5*sin(t*47)", f"{y}+4*sin(t*61)"
    if op.get("tremor"):  # tremida de impacto
        x, y = f"{x}+26*sin(t*83)*exp(-t*11)", f"{y}+20*sin(t*71)*exp(-t*11)"
    vf.append(f"crop={W}:{H}:x='{x}':y='{y}'")
    if op.get("entra") == "zoom":
        vf += [f"zoompan=z='if(lt(on\\,5)\\,1.18-0.036*on\\,1)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"
               f":d=1:s={W}x{H}:fps={FPS}", "gblur=sigma=14:enable='lt(t\\,0.13)'"]
    if op.get("clarao"):
        vf.append("fade=in:st=0:d=0.1:color=white")
    if op.get("preto"):
        vf.append("fade=in:st=0:d=0.35:color=black")
    if op.get("tag"):
        fonte = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        vf.append(f"drawtext=fontfile={fonte}:text='{op['tag']}':fontsize=46:fontcolor=white:"
                  f"box=1:boxcolor=0xE0312B@0.92:boxborderw=18:x=(w-tw)/2:y=h*0.74:"
                  f"alpha='min(1\\,t/0.12)'")
    filtro, ent = ",".join(vf), ["-i", str(M / f"{clipe}.mp4")]
    if "zero" in op:
        ent += ["-loop", "1", "-i", str(T / "zero.png")]
        ch = op["zero"]
        filtro = (f"[0:v]{filtro}[v];[1:v]scale=290:-1,format=rgba[z];[v][z]overlay="
                  f"x='{interp(ch, 1, vel)}-145':y='{interp(ch, 2, vel)}-180':shortest=1")
        run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", filtro, "-an", "-c:v", "libx264",
             "-pix_fmt", "yuv420p", "-crf", "18", str(saida)])
    else:
        run(["ffmpeg", "-v", "error", "-y", *ent, "-vf", filtro, "-an", "-c:v", "libx264",
             "-pix_fmt", "yuv420p", "-crf", "18", str(saida)])


def main():
    T.mkdir(exist_ok=True)
    png_zero(T / "zero.png")
    vozes = sorted(V.glob("b*.wav"))
    partes, inicio, palavras, t0, n_planos = [], [], [], 0.0, 0
    for i, (planos, voz) in enumerate(zip(BLOCOS, vozes)):
        atraso = 0.1 if i == 0 else 0.05
        alvo = dur(voz) + PAD + atraso + (CAUDA if i == len(BLOCOS) - 1 else 0)
        vel = sum(b - a for _, a, b, _ in planos) / alvo  # ajusta o bloco ao tempo da fala
        for j, (clipe, a, b, op) in enumerate(planos):
            seg = T / f"b{i}_{j}.mp4"
            plano(seg, clipe, a, b, op, vel)
            partes.append(seg)
            n_planos += 1
        inicio.append(t0)
        for w in json.load(open(voz.with_suffix(".json")))["words"]:
            palavras.append({"word": w["word"], "start": w["start"] + t0 + atraso,
                             "end": w["end"] + t0 + atraso})
        t0 += alvo
        print(f"fala {i+1}: {len(planos)} planos, {alvo:.2f} s, velocidade {vel:.2f}x", flush=True)
    (T / "lista.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in partes))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(T / "lista.txt"),
         "-c", "copy", str(T / "video.mp4")])
    json.dump({"words": palavras}, open(T / "palavras.json", "w"), ensure_ascii=False)

    ent, fil, n = [], [], 0
    for i, voz in enumerate(vozes):
        ms = int((inicio[i] + (0.1 if i == 0 else 0.05)) * 1000)
        ent += ["-i", str(voz)]
        fil.append(f"[{n}]adelay={ms}|{ms}[a{n}]"); n += 1
    for arq, bl, s, vol in SFX:
        ms = max(0, int((inicio[bl] + s) * 1000))
        ent += ["-i", str(S / f"{arq}.mp3")]
        fil.append(f"[{n}]volume={vol},adelay={ms}|{ms}[a{n}]"); n += 1
    fil.append("".join(f"[a{k}]" for k in range(n)) + f"amix={n}:normalize=0[m]")
    run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[m]",
         "-t", f"{t0:.2f}", str(T / "audio.wav")])
    run(["python3", "montar.py", "--clipes", str(T / "video.mp4"), "--voz", str(T / "audio.wav"),
         "--whisper", str(T / "palavras.json"), "--destaque", DESTAQUE, "--saida", str(R / "short01_v2.mp4")])
    print("ok", R / "short01_v2.mp4", f"{t0:.2f} s", n_planos, "planos")


if __name__ == "__main__":
    main()

"""Compositor 2.5D barato: imagens paradas do Gemini viram planos com câmera viva.

Camadas (fundo + personagem recortado do verde), push-in e tilt com as curvas
da casa (cubic-bezier), parallax, balanço/respiração do personagem e tremor.
Gera um .mp4 por plano (1080x1920, 30 fps) para depois juntar com montar.py.

Uso: python3 montar25d.py  (gera o teste da cena do Leo em output/teste25d/)
"""
import math
import subprocess
import numpy as np
from PIL import Image

W, H, FPS = 1080, 1920, 30
PASTA = "output/teste25d"
PRESETS = {"pico": (0.825, 0, 0.15, 1), "freio": (0.0, 0.0, 0.2, 1), "easy": (0.42, 0, 0.58, 1),
           "estalo": (0.16, 1, 0.3, 1), "linear": (0, 0, 1, 1)}


def bezier(t, curva="pico"):
    """Valor da curva cubic-bezier (estilo CSS/After Effects) no tempo t de 0 a 1."""
    x1, y1, x2, y2 = PRESETS[curva]
    t = min(max(t, 0.0), 1.0)
    lo, hi = 0.0, 1.0
    for _ in range(40):  # acha u com x(u) = t
        u = (lo + hi) / 2
        x = 3 * (1 - u) ** 2 * u * x1 + 3 * (1 - u) * u * u * x2 + u ** 3
        lo, hi = (u, hi) if x < t else (lo, u)
    return 3 * (1 - u) ** 2 * u * y1 + 3 * (1 - u) * u * u * y2 + u ** 3


def recortar_verde(caminho, cortar=True, so_ceu=False):
    """PNG com fundo chroma verde -> RGBA com alfa suave e sem respingo verde."""
    a = np.asarray(Image.open(caminho).convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    dom = g - np.maximum(r, b)                       # quanto o verde domina
    alfa = np.clip(1 - (dom - 30) / 60, 0, 1)         # 30 = sólido, 90 = transparente
    if so_ceu:                                         # chão verde vira asfalto escuro
        h = alfa.shape[0]; chao = np.zeros_like(alfa, bool); chao[int(h * 0.45):] = True
        a[chao & (alfa < 1)] = (28, 26, 40); g = a[..., 1]; alfa[chao] = 1
    g2 = np.minimum(g, np.maximum(r, b) + 10)         # tira o respingo verde das bordas
    out = np.dstack([r, g2, b, alfa * 255]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    return img.crop(img.getbbox()) if cortar else img


def camada(base, img, escala, cx, cy, rot=0.0):
    """Cola img (escalada, girada) com centro em (cx, cy) no canvas base."""
    w, h = int(img.width * escala), int(img.height * escala)
    im = img.resize((max(w, 1), max(h, 1)), Image.BICUBIC)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    pos = (int(cx - im.width / 2), int(cy - im.height / 2))
    if im.mode == "RGBA":
        base.alpha_composite(im, pos)
    else:
        base.paste(im, pos)


def tremor(f, ini, fim, amp):
    if not ini <= f < fim:
        return 0.0, 0.0
    k = amp * (1 - (f - ini) / (fim - ini))
    return k * math.sin(f * 2.7), k * math.cos(f * 3.9)


def gravar(nome, quadros, desenhar):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-pix_fmt", "yuv420p", "-crf", "18", f"{PASTA}/{nome}.mp4"],
                         stdin=subprocess.PIPE)
    for f in range(quadros):
        t = f / max(quadros - 1, 1)
        p.stdin.write(desenhar(f, t).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    print("ok", nome, quadros, "quadros")


def main():
    rua = Image.open(f"{PASTA}/fundo_rua.png").convert("RGBA")
    contra = Image.open(f"{PASTA}/fundo_contra.png").convert("RGBA")
    olhando = recortar_verde(f"{PASTA}/leo_olhando.png", cortar=False, so_ceu=True)
    andando = recortar_verde(f"{PASTA}/leo_andando.png")
    parado = recortar_verde(f"{PASTA}/leo_parado.png")
    andando.save(f"{PASTA}/leo_andando_alfa.png")
    parado.save(f"{PASTA}/leo_parado_alfa.png")
    base_bg = W / rua.width  # escala que cobre a largura

    # Plano 1 (0 a 2.12 s): rua aberta, Leo vem andando, push-in com parallax.
    def p1(f, t):
        c = Image.new("RGBA", (W, H))
        z = bezier(t, "pico")
        camada(c, rua, base_bg * (1.08 + 0.12 * z), W / 2, H / 2 + 40 * z)   # fundo: lento
        passo = math.sin(f * 0.55)
        esc = 0.55 + 0.35 * bezier(t, "freio")                               # chega perto
        camada(c, andando, esc, W / 2 + 18 * passo, H * (0.66 + 0.06 * z) - 10 * abs(passo),
               rot=2.5 * passo)
        return c

    # Plano 2 (2.12 a 4.6 s): contra-plongée, Leo parado, push-in + tilt leve.
    def p2(f, t):
        c = Image.new("RGBA", (W, H))
        z = bezier(t, "pico")
        dx, dy = tremor(f, 0, 6, 14)                                         # pancada do corte
        camada(c, contra, base_bg * (1.1 + 0.06 * z), W / 2 + dx * 0.5, H / 2 - 60 * z + dy * 0.5,
               rot=-2.0 + 3.0 * z)
        resp = 1 + 0.012 * math.sin(f * 0.25)                                # respiração
        camada(c, parado, 1.65 * (1 + 0.18 * z) * resp, W / 2 + dx, H * 0.78 + 30 * z + dy,
               rot=-2.0 + 3.0 * z)                                           # mesmo tilt: câmera
        return c

    # Plano 3 (4.6 a 7.45 s): Leo olha para cima; câmera sobe e aproxima (tilt).
    def p3(f, t):
        c = Image.new("RGBA", (W, H))
        z = bezier(t, "pico")
        esc = base_bg * (1.15 + 0.35 * z)
        camada(c, contra, base_bg * 1.2, W / 2, H / 2 + 200 * z)            # céu atrás (parallax)
        camada(c, olhando, esc, W / 2 + 25 * math.sin(f * 0.07), H / 2 + 260 * z - 60,
               rot=1.5 * (1 - z))
        return c

    gravar("p1", round(2.12 * FPS), p1)
    gravar("p2", round((4.60 - 2.12) * FPS), p2)
    gravar("p3", round((7.45 - 4.60) * FPS), p3)
    # Plano 4: herói do Vivix (já pago), do susto até o "0".
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-i", "output/comparacao/vivix.mp4",
                    "-t", "3.0", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,"
                    f"crop={W}:{H},fps={FPS}", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", f"{PASTA}/p4.mp4"], check=True)
    print("ok p4 (Vivix)")


if __name__ == "__main__":
    main()

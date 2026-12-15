"""Abre uma janela por chave, com campo oculto, e grava direto no .env.
As chaves nunca aparecem na tela nem passam pelo chat."""
import re
import tkinter as tk
from pathlib import Path

ENV = Path(__file__).with_name(".env")
CHAVES = [
    ("ELEVENLABS_API_KEY", "ElevenLabs (trilha sonora)"),
    ("OPENAI_API_KEY", "OpenAI (Whisper)"),
    ("GEMINI_API_KEY", "Gemini (voz e imagem)"),
]


def pedir(nome: str, rotulo: str, i: int) -> str | None:
    res = {"v": None}
    root = tk.Tk()
    root.title(f"Chave {i} de {len(CHAVES)}")
    root.attributes("-topmost", True)
    root.resizable(False, False)
    tk.Label(root, text=f"Cole a chave do {rotulo}:", font=("Segoe UI", 11)).pack(padx=20, pady=(18, 6), anchor="w")
    var = tk.StringVar()
    campo = tk.Entry(root, textvariable=var, show="•", width=48, font=("Segoe UI", 11))
    campo.pack(padx=20)
    campo.focus_force()
    ver = tk.BooleanVar()
    tk.Checkbutton(root, text="mostrar", variable=ver,
                   command=lambda: campo.config(show="" if ver.get() else "•")).pack(padx=16, anchor="w")

    def salvar(_=None):
        res["v"] = var.get().strip()
        root.destroy()

    botoes = tk.Frame(root)
    botoes.pack(pady=(6, 16))
    tk.Button(botoes, text="Pular", width=10, command=root.destroy).pack(side="left", padx=6)
    tk.Button(botoes, text="Salvar", width=10, command=salvar).pack(side="left", padx=6)
    root.bind("<Return>", salvar)
    root.mainloop()
    return res["v"]


texto = ENV.read_text(encoding="utf-8")
for i, (nome, rotulo) in enumerate(CHAVES, 1):
    valor = pedir(nome, rotulo, i)
    if valor:
        texto = re.sub(rf"^{nome}=.*$", lambda _m: f"{nome}={valor}", texto, flags=re.M)
        ENV.write_text(texto, encoding="utf-8")
        print(f"{nome}: salva")
    else:
        print(f"{nome}: pulada")

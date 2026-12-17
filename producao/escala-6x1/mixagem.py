# Mixagem: voz a -16 LUFS, trilha a -25 LUFS com sidechain da voz, efeitos baixos.
# Rodar de dentro de producao/escala-6x1; os stems vão para a pasta de rascunho (S).
import json, re, subprocess, unicodedata
S = "/tmp/claude-0/s/286896990636/scratchpad"
W = json.load(open("palavras.json"))
def n(x): return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', x).encode('ascii', 'ignore').decode().lower())
def w(nome, k=0): return [x["s"] for x in W if n(x["w"]) == nome][k]
ev = [("impacto", w("acabou")), ("tique", w("agora")), ("tique", w("42")),
      ("tique", w("duas")), ("tique", w("folgas")), ("impacto", w("remuneradas")),
      ("impacto", w("nao")), ("tique", w("40")),
      ("tique", w("holerite")), ("tique", w("rh")), ("tique", w("sindicato")),
      ("tique", w("salva") + 0.35)]
DUR = 26.4
def run(args): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)
# 1) voz nivelada a -16 LUFS, atrasada 0,4 s
run(["-i", "voz.mp3", "-af", "loudnorm=I=-16:TP=-2:LRA=7,adelay=400|400,apad", "-t", str(DUR), "-ar", "48000", "-ac", "2", f"{S}/v.wav"])
# 2) trilha a -30 LUFS e abafada pela voz (sidechain): cai mais ~8 dB enquanto há fala
run(["-i", "trilha.mp3", "-i", f"{S}/v.wav", "-filter_complex",
     "[0:a]loudnorm=I=-25:TP=-6:LRA=7,aresample=48000,aformat=channel_layouts=stereo,atrim=0:%s,afade=t=out:st=%s:d=1.2[m];"
     "[m][1:a]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=450:makeup=1[out]" % (DUR, DUR - 1.2),
     "-map", "[out]", "-t", str(DUR), f"{S}/m.wav"])
# 3) efeitos: baixos (pico bem abaixo da fala)
ins, f, lab = [], [], []
for i, (k, t) in enumerate(ev):
    ins += ["-i", f"{S}/{k}.wav"]
    ms = int(t * 1000)
    vol = 0.10 if k == "impacto" else 0.07
    f.append(f"[{i}:a]aresample=48000,volume={vol},adelay={ms}|{ms},apad[s{i}]"); lab.append(f"[s{i}]")
f.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,atrim=0:{DUR}[out]")
run([*ins, "-filter_complex", ";".join(f), "-map", "[out]", "-t", str(DUR), f"{S}/fx.wav"])

"""Cena de teste (5 s, 24 fps): Leo anda, para, olha para cima, o '0' acende, rosto -> assustado.
Câmera: push-in com a curva 'pico' + tremor no susto.

    python3 blender/cena_teste.py [amostras] [saida_dir]
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boneco import _mat, criar_boneco  # noqa: E402
from curvas import animar  # noqa: E402

AMOSTRAS = int(sys.argv[1]) if len(sys.argv) > 1 else 8
SAIDA = sys.argv[2] if len(sys.argv) > 2 else "/home/user/projeto-animacao/output/blender/cena_teste"
FPS, DUR = 24, 5
N = FPS * DUR

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N
random.seed(7)

# ---------- cenário: rua low-poly ao entardecer ----------
def caixa(loc, esc, mat, bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.scale = esc
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        m = o.modifiers.new("b", "BEVEL"); m.width, m.segments = bevel, 2
    o.data.materials.append(mat)
    return o

chao = _mat("rua", (0.12, 0.12, 0.15), 0.85)
calcada = _mat("calcada", (0.3, 0.28, 0.3), 0.9)
caixa((0, 10, -0.05), (4, 40, 0.05), chao, 0)
for x in (-6, 6):
    caixa((x, 10, 0.05), (2, 40, 0.1), calcada, 0)
cores_casa = [(0.55, 0.25, 0.2), (0.2, 0.3, 0.45), (0.5, 0.42, 0.3), (0.3, 0.35, 0.3), (0.45, 0.2, 0.3)]
telhado = _mat("telhado", (0.12, 0.08, 0.1), 0.8)
janela = _mat("janela", (1.0, 0.5, 0.18), 0.5, emit=3)
for lado in (-1, 1):
    y = -2
    while y < 40:
        larg = random.uniform(3, 5); alt = random.uniform(3.5, 7)
        x = lado * (9 + larg / 2)
        caixa((x, y + larg / 2, alt / 2), (larg / 2, larg / 2, alt / 2), _mat(f"casa{random.randrange(5)}", cores_casa[random.randrange(5)], 0.85))
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=larg * 0.75, depth=2, location=(x, y + larg / 2, alt + 1), rotation=(0, 0, math.radians(45)))
        bpy.context.object.data.materials.append(telhado)
        for jz in range(1, int(alt // 2) + 1):
            caixa((x - lado * (larg / 2 + 0.01), y + larg / 2, jz * 1.8), (0.02, 0.4, 0.5), janela, 0)
        y += larg + random.uniform(0.3, 1.5)
# postes com lanterna
poste = _mat("poste", (0.05, 0.05, 0.06), 0.6)
luz_lant = _mat("lanterna", (1.0, 0.45, 0.12), 0.4, emit=6)
for y in range(0, 40, 8):
    for x in (-4.6, 4.6):
        caixa((x, y, 1.6), (0.08, 0.08, 1.6), poste, 0)
        caixa((x, y, 3.3), (0.22, 0.22, 0.28), luz_lant, 0.02)
# montanhas pontudas e pinheiros
mont = _mat("montanha", (0.1, 0.09, 0.14), 0.9)
for i in range(10):
    bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=random.uniform(6, 10), depth=random.uniform(14, 24),
                                    location=(random.uniform(-30, 30), random.uniform(55, 75), 6))
    bpy.context.object.data.materials.append(mont)
pinho = _mat("pinho", (0.05, 0.16, 0.1), 0.85)
for i in range(12):
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=1.2, depth=4.5,
                                    location=(random.choice([-1, 1]) * random.uniform(14, 20), random.uniform(10, 45), 2.2))
    bpy.context.object.data.materials.append(pinho)

# ---------- céu, névoa e luz dramática ----------
w = bpy.data.worlds.new("ceu"); sc.world = w; w.use_nodes = True
nt = w.node_tree
bg = nt.nodes["Background"]
grad = nt.nodes.new("ShaderNodeTexGradient"); coord = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(coord.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.5, (0.55, 0.16, 0.1, 1)
ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.62, (0.05, 0.04, 0.12, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.8
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(80), 0, math.radians(180)))
sol = bpy.context.object; sol.data.energy = 1.6; sol.data.color = (1, 0.5, 0.3); sol.data.angle = math.radians(3)
bpy.ops.object.light_add(type="AREA", location=(0, 6, 5))  # contra-luz azul (rim)
r = bpy.context.object; r.data.energy = 350; r.data.size = 4; r.data.color = (0.35, 0.6, 1)
r.rotation_euler = (math.radians(-60), 0, 0)
# névoa volumétrica leve
bpy.ops.mesh.primitive_cube_add(location=(0, 20, 6)); nev = bpy.context.object; nev.scale = (40, 40, 6)
mv = bpy.data.materials.new("nevoa"); mv.use_nodes = True
mv.node_tree.nodes.remove(mv.node_tree.nodes["Principled BSDF"])
vol = mv.node_tree.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.004
vol.inputs["Color"].default_value = (0.9, 0.6, 0.6, 1)
mv.node_tree.links.new(vol.outputs[0], mv.node_tree.nodes["Material Output"].inputs["Volume"])
nev.data.materials.append(mv)

# ---------- personagem ----------
leo = criar_boneco("leo")
P = leo.partes
raiz = leo.raiz
# anda de y=6 até y=1 entre os quadros 1 e 50 (freia no fim)
animar(raiz, "location", 1, 6.0, 1.0, 1, 50, "freio")
# ciclo de passos: pernas/braços alternando, amplitude caindo até parar
passo = 12  # quadros por passo
for i, q in enumerate(range(1, 50, passo)):
    amp = 32 * (1 - q / 60)
    s = 1 if i % 2 == 0 else -1
    for parte, sinal in (("perna_e", s), ("perna_d", -s), ("braco_e", -s), ("braco_d", s)):
        animar(P[parte], "rotation_euler", 0, math.radians(-sinal * amp), math.radians(sinal * amp), q, q + passo, "easy")
    animar(P["tronco"], "location", 2, 1.0, 1.06, q, q + passo // 2, "easy")
    animar(P["tronco"], "location", 2, 1.06, 1.0, q + passo // 2, q + passo, "easy")
for parte in ("perna_e", "perna_d", "braco_e", "braco_d"):
    animar(P[parte], "rotation_euler", 0, P[parte].rotation_euler.x, 0.0, 49, 56, "out")
# respira parado
animar(P["tronco"], "scale", 2, 1.0, 1.02, 56, 80, "easy")
# olha para cima (cabeça) com a curva da casa, no quadro 62
animar(P["cabeca"], "rotation_euler", 0, 0.0, math.radians(-24), 58, 72, "pico")
# susto: braços abrem um pouco
animar(P["braco_e"], "rotation_euler", 1, 0.0, math.radians(-25), 74, 80, "estalo")
animar(P["braco_d"], "rotation_euler", 1, 0.0, math.radians(25), 74, 80, "estalo")
leo.rosto(1, "neutro")
leo.rosto(76, "assustado")

# número brilhante sobre a cabeça: acende no quadro 66
bpy.ops.object.text_add(location=(0, 0, 3.55), rotation=(math.radians(90), 0, 0))
num = bpy.context.object; num.parent = raiz
num.data.body = "0"; num.data.align_x = "CENTER"; num.data.size = 0.75; num.data.extrude = 0.04
mn = _mat("numero", (0.2, 0.9, 1.0), 0.3, emit=0)
num.data.materials.append(mn)
em = mn.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
em.default_value = 0; em.keyframe_insert("default_value", frame=64)
em.default_value = 18; em.keyframe_insert("default_value", frame=70)
for i in range(3):
    animar(num, "scale", i, 0.0, 0.0, 1, 64, "linear"); animar(num, "scale", i, 0.0, 1.0, 64, 72, "passa")
bpy.ops.object.light_add(type="POINT", location=(0, -0.4, 3.4)); pl = bpy.context.object; pl.parent = raiz
pl.data.color = (0.3, 0.9, 1); pl.data.energy = 0; pl.data.keyframe_insert("energy", frame=64)
pl.data.energy = 120; pl.data.keyframe_insert("energy", frame=70)

# ---------- câmera: push-in 'pico' + tremor no susto ----------
bpy.ops.object.camera_add(location=(0, -7.5, 1.7), rotation=(math.radians(88), 0, 0))
cam = bpy.context.object; sc.camera = cam; cam.data.lens = 32
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8; cam.data.dof.focus_object = P["cabeca"]
animar(cam, "location", 1, -7.5, -3.2, 1, 72, "pico")      # aproxima
animar(cam, "location", 2, 1.7, 2.3, 1, 72, "pico")
animar(cam, "rotation_euler", 0, math.radians(88), math.radians(97), 50, 76, "pico")  # contra-plongée leve
for i, q in enumerate(range(76, 88, 2)):                      # shake decrescente
    a = 0.06 * (1 - i / 6)
    animar(cam, "location", 0, a * (1 if i % 2 else -1), -a * (1 if i % 2 else -1), q, q + 2, "linear")
animar(cam, "location", 1, -3.2, -2.9, 88, N, "out")         # deriva lenta no fim (nunca parada)

# ---------- render ----------
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"; sc.cycles.samples = AMOSTRAS; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"
os.makedirs(SAIDA, exist_ok=True)
sc.render.filepath = SAIDA + "/q_"
if os.environ.get("SO_QUADROS"):
    for q in map(int, os.environ["SO_QUADROS"].split(",")):
        sc.frame_set(q); sc.render.filepath = f"{SAIDA}/previa_{q:03d}.png"
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
print("FIM")

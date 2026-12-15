"""Teste: boneco de blocos + cenário low-poly, render de 1 quadro, mede o tempo."""
import bpy, time, sys, math
eng = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(nome, cor, emit=0):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*cor, 1); b.inputs["Roughness"].default_value = 0.65
    if emit: b.inputs["Emission Color"].default_value = (*cor, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def cubo(nome, loc, esc, m, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = nome
    o.scale = esc; bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 3
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
pele = mat("pele", (0.95, 0.78, 0.6)); azul = mat("jaqueta", (0.05, 0.07, 0.2)); preto = mat("cabelo", (0.02, 0.02, 0.025))
cubo("perna_e", (-0.27, 0, 0.5), (0.25, 0.25, 0.5), preto); cubo("perna_d", (0.27, 0, 0.5), (0.25, 0.25, 0.5), preto)
cubo("tronco", (0, 0, 1.5), (0.55, 0.3, 0.5), azul)
cubo("braco_e", (-0.8, 0, 1.5), (0.24, 0.24, 0.5), azul); cubo("braco_d", (0.8, 0, 1.5), (0.24, 0.24, 0.5), azul)
cubo("cabeca", (0, 0, 2.45), (0.42, 0.42, 0.42), pele, 0.12); cubo("cabelo", (0, 0.03, 2.86), (0.46, 0.46, 0.14), preto, 0.05)
# rosto de decalque: olhos e boca chapados
olho = mat("olho", (0.02, 0.02, 0.02))
for x in (-0.15, 0.15): cubo("olho", (x, -0.42, 2.5), (0.05, 0.01, 0.07), olho, 0.02)
cubo("boca", (0, -0.42, 2.3), (0.1, 0.01, 0.015), olho, 0.005)
# número brilhante
bpy.ops.object.text_add(location=(0, 0, 3.4), rotation=(math.radians(90), 0, 0)); t = bpy.context.object
t.data.body = "0"; t.data.align_x = "CENTER"; t.data.size = 0.6; t.data.extrude = 0.03; t.data.materials.append(mat("num", (0.2, 0.9, 1.0), 8))
# chão, montanhas low-poly, pinheiros
cubo("chao", (0, 0, -0.05), (30, 30, 0.05), mat("chao", (0.18, 0.2, 0.25)), 0)
mm = mat("mont", (0.12, 0.13, 0.18)); pm = mat("pinho", (0.08, 0.25, 0.15))
import random; random.seed(3)
for i in range(9):
    bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=random.uniform(2, 4), depth=random.uniform(5, 9), location=(random.uniform(-14, 14), random.uniform(12, 20), 2)); bpy.context.object.data.materials.append(mm)
for i in range(14):
    x = random.choice([-1, 1]) * random.uniform(2.5, 7); y = random.uniform(-1, 10)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.7, depth=2.6, location=(x, y, 1.3)); bpy.context.object.data.materials.append(pm)
# luz dramática: lua vermelha + contra-luz
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(60), 0, math.radians(200))); bpy.context.object.data.energy = 2; bpy.context.object.data.color = (1, 0.45, 0.3)
bpy.ops.object.light_add(type="AREA", location=(0, 4, 4)); l = bpy.context.object; l.data.energy = 600; l.data.size = 3; l.data.color = (0.3, 0.6, 1)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.25, 0.08, 0.06, 1)
# câmera vertical, contra-plongée leve
bpy.ops.object.camera_add(location=(0, -6.5, 2.2), rotation=(math.radians(86), 0, 0)); sc.camera = bpy.context.object; sc.camera.data.lens = 35
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
if eng == "eevee":
    sc.render.engine = "BLENDER_EEVEE"
    try: sc.eevee.taa_render_samples = 16
    except: pass
if eng == "workbench":
    sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.show_shadows = True; sc.display.shading.color_type = "MATERIAL"
if eng in ("cycles","leve"):
    sc.render.resolution_x, sc.render.resolution_y = (540, 960) if eng=="leve" else (720, 1280)
    sc.render.engine = "CYCLES"; sc.cycles.samples = (8 if eng=="leve" else 24); sc.cycles.use_denoising = True; sc.cycles.device = "CPU"
sc.render.filepath = f"/home/user/projeto-animacao/output/blender/teste_{eng}.png"
t0 = time.time(); bpy.ops.render.render(write_still=True); print(f"RENDER {eng}: {time.time()-t0:.1f}s")

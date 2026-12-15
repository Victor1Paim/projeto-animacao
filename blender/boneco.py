"""Boneco de blocos reaproveitável (estilo das referências ref4/ref5).

    from boneco import criar_boneco
    b = criar_boneco("leo", cores={...})
    b.raiz      -> objeto vazio que move o boneco inteiro
    b.partes    -> dict: cabeca, tronco, braco_e, braco_d, perna_e, perna_d (giram no ombro/quadril/pescoço)
    b.rosto(q, "assustado") -> troca o decalque do rosto no quadro q (troca instantânea, como nas refs)

Rostos: neutro, sorriso, assustado, bravo, triste.
"""
import math
import bpy

ROSTOS = ("neutro", "sorriso", "assustado", "bravo", "triste")


def _mat(nome, cor, rough=0.7, emit=0.0):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*cor, 1)
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = (*cor, 1)
        p.inputs["Emission Strength"].default_value = emit
    return m


def _bloco(nome, tam, centro, mat, pai, bevel=0.06):
    """Cria um bloco com bevel. 'centro' é relativo ao pai."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = nome
    o.scale = tam
    bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new("bevel", "BEVEL")
    md.width, md.segments = bevel, 3
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    o.parent = pai
    o.location = centro
    return o


def _pivo(nome, loc, pai):
    e = bpy.data.objects.new(nome, None)
    bpy.context.collection.objects.link(e)
    e.empty_display_size = 0.1
    e.parent = pai
    e.location = loc
    return e


def _rosto(cab, nome, preto, branco):
    """Decalque 2D: peças finas na frente da cabeça (y negativo = frente)."""
    g = _pivo(f"rosto_{nome}", (0, -0.43, 0), cab)
    olho = lambda x, w, h, z=0.05: _bloco("o", (w, 0.012, h), (x, 0, z), preto, g, 0.01)
    if nome == "neutro":
        olho(-0.15, 0.08, 0.12); olho(0.15, 0.08, 0.12)
        _bloco("boca", (0.18, 0.012, 0.025), (0, 0, -0.17), preto, g, 0.005)
    elif nome == "sorriso":
        for x in (-0.15, 0.15):
            _bloco("o", (0.12, 0.012, 0.035), (x, 0, 0.06), preto, g, 0.005)
        _bloco("boca", (0.22, 0.012, 0.03), (0, 0, -0.15), preto, g, 0.005)
        _bloco("canto_e", (0.03, 0.012, 0.06), (-0.12, 0, -0.12), preto, g, 0.005)
        _bloco("canto_d", (0.03, 0.012, 0.06), (0.12, 0, -0.12), preto, g, 0.005)
    elif nome == "assustado":
        for x in (-0.16, 0.16):
            _bloco("branco", (0.16, 0.012, 0.18), (x, 0, 0.05), branco, g, 0.03)
            _bloco("pupila", (0.06, 0.02, 0.07), (x, -0.006, 0.05), preto, g, 0.01)
            _bloco("sobr", (0.14, 0.012, 0.03), (x, 0, 0.2), preto, g, 0.005)
        _bloco("boca", (0.1, 0.012, 0.12), (0, 0, -0.2), preto, g, 0.03)
    elif nome == "bravo":
        olho(-0.15, 0.1, 0.07, 0.03); olho(0.15, 0.1, 0.07, 0.03)
        e = _bloco("sobr_e", (0.16, 0.012, 0.035), (-0.15, 0, 0.15), preto, g, 0.005); e.rotation_euler.y = math.radians(-20)
        d = _bloco("sobr_d", (0.16, 0.012, 0.035), (0.15, 0, 0.15), preto, g, 0.005); d.rotation_euler.y = math.radians(20)
        _bloco("boca", (0.2, 0.012, 0.03), (0, 0, -0.18), preto, g, 0.005)
    elif nome == "triste":
        olho(-0.15, 0.08, 0.1); olho(0.15, 0.08, 0.1)
        e = _bloco("sobr_e", (0.14, 0.012, 0.03), (-0.15, 0, 0.17), preto, g, 0.005); e.rotation_euler.y = math.radians(18)
        d = _bloco("sobr_d", (0.14, 0.012, 0.03), (0.15, 0, 0.17), preto, g, 0.005); d.rotation_euler.y = math.radians(-18)
        _bloco("boca", (0.16, 0.012, 0.025), (0, 0, -0.18), preto, g, 0.005)
    return g


class Boneco:
    def __init__(self, raiz, partes, rostos):
        self.raiz, self.partes, self.rostos = raiz, partes, rostos

    def rosto(self, quadro, nome):
        """Troca instantânea do decalque (interpolação constante)."""
        for n, g in self.rostos.items():
            esconder = n != nome
            for o in [g, *g.children_recursive]:
                o.hide_render = o.hide_viewport = esconder
                o.keyframe_insert("hide_render", frame=quadro)
                o.keyframe_insert("hide_viewport", frame=quadro)
                if o.animation_data and o.animation_data.action:
                    _constante(o)


def _constante(o):
    act = o.animation_data.action
    curvas = getattr(act, "fcurves", None)
    if curvas is None:
        from bpy_extras import anim_utils
        curvas = anim_utils.action_get_channelbag_for_slot(act, o.animation_data.action_slot).fcurves
    for fc in curvas:
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"


def criar_boneco(nome, pele=(0.95, 0.78, 0.6), camisa=(0.05, 0.07, 0.2), calca=(0.03, 0.03, 0.04),
                 cabelo=(0.02, 0.02, 0.025), detalhe=(0.7, 0.05, 0.05)):
    m_pele, m_cam = _mat(f"{nome}_pele", pele), _mat(f"{nome}_camisa", camisa)
    m_calca, m_cab = _mat(f"{nome}_calca", calca), _mat(f"{nome}_cabelo", cabelo, 0.5)
    m_det = _mat(f"{nome}_detalhe", detalhe)
    preto, branco = _mat("decalque_preto", (0.01, 0.01, 0.01), 0.9), _mat("decalque_branco", (0.95, 0.95, 0.95), 0.9)

    raiz = _pivo(f"{nome}", (0, 0, 0), None)
    tronco = _pivo(f"{nome}_tronco", (0, 0, 1.0), raiz)          # quadril
    _bloco("torso", (1.0, 0.5, 1.0), (0, 0, 0.5), m_cam, tronco)
    _bloco("faixa", (0.08, 0.52, 0.98), (0, 0, 0.5), m_det, tronco, 0.01)
    pescoco = _pivo(f"{nome}_cabeca", (0, 0, 1.0), tronco)
    cab = _bloco("cabeca", (0.82, 0.82, 0.82), (0, 0, 0.45), m_pele, pescoco, 0.14)
    _bloco("cabelo", (0.9, 0.9, 0.24), (0, 0.03, 0.42), m_cab, cab, 0.06)
    _bloco("franja", (0.9, 0.2, 0.22), (0, -0.37, 0.27), m_cab, cab, 0.05)
    rostos = {r: _rosto(cab, r, preto, branco) for r in ROSTOS}

    def membro(lado, x, z_pivo, comp, mat, pai, chave):
        p = _pivo(f"{nome}_{chave}", (x, 0, z_pivo), pai)
        _bloco(chave, (0.46 if "braco" in chave else 0.48, 0.48, comp), (0, 0, -comp / 2), mat, p)
        return p

    partes = {
        "tronco": tronco,
        "cabeca": pescoco,
        "braco_e": membro("e", -0.74, 0.95, 1.0, m_cam, tronco, "braco_e"),
        "braco_d": membro("d", 0.74, 0.95, 1.0, m_cam, tronco, "braco_d"),
        "perna_e": membro("e", -0.26, 0.0, 1.0, m_calca, tronco, "perna_e"),
        "perna_d": membro("d", 0.26, 0.0, 1.0, m_calca, tronco, "perna_d"),
    }
    for p in ("braco_e", "braco_d"):  # mãos cor de pele
        _bloco("mao", (0.44, 0.44, 0.18), (0, 0, -0.96), m_pele, partes[p], 0.05)
    b = Boneco(raiz, partes, rostos)
    b.rosto(1, "neutro")
    return b

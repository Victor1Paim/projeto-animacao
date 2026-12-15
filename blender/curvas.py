"""Curvas de animação do Editor de Curvas (ferramentas/editor_de_curvas.html) aplicadas no Blender.

Duas formas de usar:

1) Preset pelo nome (os mesmos do editor):
       from curvas import animar
       animar(obj, "location", 2, 0.0, 3.0, quadro_ini=1, quadro_fim=37, curva="pico")
   anima obj.location[2] de 0 a 3 entre os quadros 1 e 37 com a curva "Pico".

2) JSON do botão "Copiar chaves" do editor (velocidade %/s + influência %):
       animar_json(obj, "location", 1, -6.5, -4.0, quadro_ini=1, json_editor=texto)
   O valor 0..100% do editor vira o intervalo v0..v1, e o tempo do editor
   vira quadros a partir de quadro_ini, no fps da cena.
"""
import json

# (x1, y1, x2, y2) = cubic-bezier, iguais aos presets do editor
PRESETS = {
    "pico": (0.825, 0.0, 0.15, 1.0),
    "pico_suave": (0.695, 0.0, 0.29, 1.0),
    "arranque": (1.0, 0.0, 0.75, 1.0),
    "freio": (0.35, 0.0, 0.0, 1.0),
    "geo": (0.37, 0.0, 0.33, 0.98),
    "easy": (1 / 3, 0.0, 2 / 3, 1.0),
    "suave": (0.4, 0.0, 0.2, 1.0),
    "in": (0.42, 0.0, 1.0, 1.0),
    "out": (0.0, 0.0, 0.58, 1.0),
    "estalo": (0.16, 1.0, 0.3, 1.0),
    "passa": (0.34, 1.56, 0.64, 1.0),
    "linear": (0.0, 0.0, 1.0, 1.0),
}


def _chave(fc, quadro, valor):
    k = fc.keyframe_points.insert(quadro, valor, options={"FAST"})
    k.interpolation = "BEZIER"
    k.handle_left_type = k.handle_right_type = "FREE"
    return k


def _fcurve(obj, prop, indice):
    """Acha ou cria a fcurve de obj.<prop>[indice] SEM deixar chave extra."""
    def achar():
        ad = obj.animation_data
        if not ad or not ad.action:
            return None
        act = ad.action
        curvas = getattr(act, "fcurves", None)
        if curvas is None:  # Blender 4.4+/5.x: actions em camadas
            from bpy_extras import anim_utils
            cb = anim_utils.action_get_channelbag_for_slot(act, ad.action_slot)
            curvas = cb.fcurves if cb else []
        for fc in curvas:
            if fc.data_path == prop and fc.array_index == indice:
                return fc
        return None

    fc = achar()
    if fc is None:
        obj.keyframe_insert(data_path=prop, index=indice)  # cria o canal
        fc = achar()
        fc.keyframe_points.clear()  # remove a chave provisória no quadro atual
    return fc


def animar(obj, prop, indice, v0, v1, quadro_ini, quadro_fim, curva="pico"):
    """Anima obj.<prop>[indice] de v0 a v1 com um preset (nome) ou tupla cubic-bezier."""
    x1, y1, x2, y2 = PRESETS[curva] if isinstance(curva, str) else curva
    fc = _fcurve(obj, prop, indice)
    existe = lambda q: any(abs(k.co[0] - q) < 1e-3 for k in fc.keyframe_points)
    ja_ini, ja_fim = existe(quadro_ini), existe(quadro_fim)
    if ja_ini:  # guarda a alça de entrada do trecho anterior
        k0 = next(k for k in fc.keyframe_points if abs(k.co[0] - quadro_ini) < 1e-3)
        hl_ini = tuple(k0.handle_left)
    if ja_fim:
        k1 = next(k for k in fc.keyframe_points if abs(k.co[0] - quadro_fim) < 1e-3)
        hr_fim = tuple(k1.handle_right)
    _chave(fc, quadro_ini, v0); _chave(fc, quadro_fim, v1)
    # inserir chaves realoca a lista: buscar de novo pelo quadro
    a = next(k for k in fc.keyframe_points if abs(k.co[0] - quadro_ini) < 1e-3)
    b = next(k for k in fc.keyframe_points if abs(k.co[0] - quadro_fim) < 1e-3)
    dt, dv = quadro_fim - quadro_ini, v1 - v0
    a.handle_right = (quadro_ini + x1 * dt, v0 + y1 * dv)
    b.handle_left = (quadro_ini + x2 * dt, v0 + y2 * dv)
    # alças de fora do trecho: mantém as do trecho vizinho, se houver
    a.handle_left = hl_ini if ja_ini else (quadro_ini - x1 * dt, v0 - y1 * dv)
    b.handle_right = hr_fim if ja_fim else (quadro_fim + (1 - x2) * dt, v1 + (1 - y2) * dv)
    fc.update()
    return fc


def animar_json(obj, prop, indice, v0, v1, quadro_ini, json_editor, fps=None):
    """Aplica as chaves copiadas do editor (formato do botão 'Copiar chaves')."""
    import bpy
    d = json.loads(json_editor) if isinstance(json_editor, str) else json_editor
    fps = fps or bpy.context.scene.render.fps
    ch = d["chaves"]
    esc = (v1 - v0) / 100.0  # % do editor -> unidade real
    q = lambda t: quadro_ini + t * fps
    fc = _fcurve(obj, prop, indice)
    for c in ch:
        _chave(fc, q(c["t"]), v0 + c["valor_pct"] * esc)
    # inserir chaves realoca a lista: buscar de novo pelo quadro
    pts = [next(k for k in fc.keyframe_points if abs(k.co[0] - q(c["t"])) < 1e-3) for c in ch]
    for i, c in enumerate(ch):
        k = pts[i]
        if i + 1 < len(ch):  # alça de saída
            dt = ch[i + 1]["t"] - c["t"]
            infl = c["saida"]["infl_pct"] / 100.0
            k.handle_right = (q(c["t"] + infl * dt), k.co[1] + c["saida"]["vel"] * esc * infl * dt)
        if i > 0:  # alça de entrada
            dt = c["t"] - ch[i - 1]["t"]
            infl = c["entrada"]["infl_pct"] / 100.0
            k.handle_left = (q(c["t"] - infl * dt), k.co[1] - c["entrada"]["vel"] * esc * infl * dt)
        if c.get("hold"):
            k.interpolation = "CONSTANT"
    fc.update()
    return fc

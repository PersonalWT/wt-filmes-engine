"""Monta a cena no Blender e renderiza quadro a quadro.

Uso: blender -b -P engine/render.py -- saida [previa|video]
"""
import json
import math
import sys
import time
from pathlib import Path

import bpy

RAIZ = Path(__file__).resolve().parent.parent

# Rhubarb: forma -> (largura, altura) da boca
BOCAS = {"X": (0.16, 0.025), "A": (0.15, 0.03), "B": (0.17, 0.05), "C": (0.18, 0.09),
         "D": (0.20, 0.15), "E": (0.14, 0.11), "F": (0.08, 0.08), "G": (0.16, 0.05),
         "H": (0.17, 0.10)}
# expressão -> (inclinação das sobrancelhas, altura das sobrancelhas, abertura dos olhos)
EXPRESSOES = {"neutro": (0.0, 0.0, 1.0), "feliz": (-0.08, 0.02, 0.85),
              "triste": (-0.35, 0.0, 0.8), "bravo": (0.40, -0.025, 0.8),
              "surpreso": (0.0, 0.07, 1.3)}

_materiais = {}


def material(cor):
    if cor not in _materiais:
        linear = []
        for i in (1, 3, 5):
            c = int(cor[i:i + 2], 16) / 255
            linear.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
        m = bpy.data.materials.new(cor)
        m.use_nodes = True
        bsdf = m.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Base Color"].default_value = (*linear, 1)
        bsdf.inputs["Roughness"].default_value = 0.75
        _materiais[cor] = m
    return _materiais[cor]


def junta(nome, pai=None, local=(0, 0, 0)):
    o = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(o)
    o.parent = pai
    o.location = local
    return o


def caixa(tamanho, local, cor, pai=None, borda=0.03):
    x, y, z = (s / 2 for s in tamanho)
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z),
         (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    malha = bpy.data.meshes.new("caixa")
    malha.from_pydata(v, [], f)
    malha.materials.append(material(cor))
    o = bpy.data.objects.new("caixa", malha)
    bpy.context.scene.collection.objects.link(o)
    o.parent = pai
    o.location = local
    if borda:
        mod = o.modifiers.new("borda", "BEVEL")
        mod.width = min(borda, min(tamanho) * 0.3)
        mod.segments = 2
    return o


class Personagem:
    """Boneco blocky com juntas: raiz > corpo > pescoço, ombros, quadris."""

    def __init__(self, dados, x):
        self.x = x
        self.giro = 0.30 if x < 0 else -0.30
        self.raiz = junta(dados["nome"], local=(x, 0, 0))
        self.corpo = junta("corpo", self.raiz)
        pele, camisa, calca = dados["pele"], dados["camisa"], dados["calca"]

        for lado in (-1, 1):
            quadril = junta("quadril", self.corpo, (lado * 0.14, 0, 0.70))
            caixa((0.24, 0.28, 0.60), (0, 0, -0.30), calca, quadril)
            caixa((0.26, 0.38, 0.14), (0, -0.04, -0.63), dados["sapato"], quadril)

        caixa((0.58, 0.34, 0.68), (0, 0, 1.04), camisa, self.corpo, 0.06)

        self.bracos = {}
        for lado in (-1, 1):
            ombro = junta("ombro", self.corpo, (lado * 0.39, 0, 1.32))
            caixa((0.18, 0.22, 0.34), (0, 0, -0.14), camisa, ombro)
            caixa((0.16, 0.20, 0.28), (0, 0, -0.44), pele, ombro)
            self.bracos[lado] = ombro

        self.cabeca = junta("cabeca", self.corpo, (0, 0, 1.40))
        caixa((0.66, 0.56, 0.60), (0, 0, 0.31), pele, self.cabeca, 0.11)
        self.olhos, self.sobrancelhas = [], {}
        for lado in (-1, 1):
            olho = junta("olho", self.cabeca, (lado * 0.15, -0.285, 0.36))
            caixa((0.11, 0.02, 0.13), (0, 0, 0), "#FFFFFF", olho, 0.008)
            caixa((0.065, 0.02, 0.085), (0, -0.012, -0.005), "#241A14", olho, 0.008)
            self.olhos.append(olho)
            self.sobrancelhas[lado] = caixa(
                (0.17, 0.025, 0.04), (lado * 0.15, -0.30, 0.47), dados["cabelo"], self.cabeca, 0.008)
        self.boca = caixa((1.0, 0.025, 1.0), (0, -0.29, 0.17), "#7A2630", self.cabeca, 0)
        self.boca.scale = (0.16, 1, 0.025)

        cabelo = dados["cabelo"]
        caixa((0.70, 0.60, 0.14), (0, 0.01, 0.62), cabelo, self.cabeca, 0.06)
        caixa((0.70, 0.10, 0.46), (0, 0.29, 0.38), cabelo, self.cabeca, 0.04)
        if dados["penteado"] == "coques":
            for lado in (-1, 1):
                caixa((0.22, 0.22, 0.22), (lado * 0.27, 0.03, 0.77), cabelo, self.cabeca, 0.09)
        else:
            caixa((0.40, 0.30, 0.18), (0.05, -0.12, 0.74), cabelo, self.cabeca, 0.07)

    def posar(self, t, fala):
        """Pose no instante t. 'fala' é a fala atual deste personagem, ou None."""
        fase = self.x * 3
        self.corpo.location = (0, 0, 0.008 * math.sin(t * 2.4 + fase))
        self.cabeca.rotation_euler = (0, 0.02 * math.sin(t * 1.3 + fase), 0)
        self.raiz.rotation_euler = (0, 0, self.giro)
        for lado, ombro in self.bracos.items():
            ombro.rotation_euler = (0.04 * math.sin(t * 2.4 + fase), -lado * 0.08, 0)

        expressao = fala.get("expressao", "neutro") if fala else "neutro"
        inclinacao, altura, abertura = EXPRESSOES[expressao]
        for lado, sob in self.sobrancelhas.items():
            sob.rotation_euler = (0, -lado * inclinacao, 0)
            sob.location = (lado * 0.15, -0.30, 0.47 + altura)
        piscando = (t + abs(fase)) % 3.4 < 0.12
        for olho in self.olhos:
            olho.scale = (1, 1, 0.1 if piscando else abertura)

        forma = "X"
        if fala:
            local = t - fala["inicio"]
            forma = next((c["value"] for c in fala["boca"] if c["start"] <= local < c["end"]), "X")
        largura, abre = BOCAS.get(forma, BOCAS["X"])
        if expressao == "feliz":
            largura *= 1.25
        self.boca.scale = (largura, 1, abre)

        if fala:
            self.gesto(fala.get("gesto", "nenhum"), t - fala["inicio"], fala["fim"] - fala["inicio"])

    def gesto(self, nome, local, dur):
        peso = max(0.0, min(1.0, local / 0.25, (dur - local) / 0.25))
        # braço do lado do outro personagem
        lado = 1 if self.x < 0 else -1
        braco = self.bracos[lado]
        if nome == "acenar":
            braco.rotation_euler = (0, -lado * peso * (2.4 + 0.3 * math.sin(local * 11)), 0)
        elif nome == "apontar":
            braco.rotation_euler = (-1.45 * peso, -lado * 0.35 * peso, 0)
        elif nome == "explicar":
            for l, ombro in self.bracos.items():
                ombro.rotation_euler = (-peso * (0.8 + 0.2 * math.sin(local * 5 + l)),
                                        -l * 0.45 * peso, 0)
        elif nome == "pensar":
            braco.rotation_euler = (-2.0 * peso, lado * 0.45 * peso, 0)
            self.cabeca.rotation_euler = (0, lado * 0.14 * peso, 0)
        elif nome == "pular":
            z = abs(math.sin(local * 6)) * 0.22 * peso
            self.corpo.location = (0, 0, z)
            for l, ombro in self.bracos.items():
                ombro.rotation_euler = (0, -l * 2.5 * peso, 0)


def cenario_sala():
    caixa((9, 8, 0.2), (0, -1.5, -0.1), "#B9824F", borda=0)
    for i in range(-6, 7):
        caixa((0.02, 8, 0.004), (i * 0.55, -1.5, 0.002), "#8F6038", borda=0)
    caixa((9, 0.2, 6), (0, 1.9, 3), "#F3D9A4", borda=0)
    caixa((9, 0.06, 0.16), (0, 1.78, 0.08), "#FFFFFF", borda=0)
    # janela
    caixa((1.5, 0.08, 1.3), (-0.95, 1.76, 2.45), "#FFFFFF")
    caixa((1.34, 0.09, 1.14), (-0.95, 1.75, 2.45), "#8FD0F2")
    caixa((0.06, 0.11, 1.14), (-0.95, 1.74, 2.45), "#FFFFFF")
    caixa((1.34, 0.11, 0.06), (-0.95, 1.74, 2.45), "#FFFFFF")
    # quadro
    caixa((0.85, 0.07, 0.65), (0.95, 1.76, 2.55), "#6A4630")
    caixa((0.70, 0.08, 0.50), (0.95, 1.75, 2.55), "#F08A4B")
    # sofá
    caixa((2.3, 0.75, 0.42), (0, 1.25, 0.30), "#4C7FB0", borda=0.10)
    caixa((2.3, 0.28, 0.75), (0, 1.60, 0.80), "#4C7FB0", borda=0.10)
    for lado in (-1, 1):
        caixa((0.30, 0.78, 0.62), (lado * 1.25, 1.25, 0.42), "#3F6E9B", borda=0.10)
    # tapete
    caixa((2.9, 1.9, 0.02), (0, -0.1, 0.01), "#C8556A", borda=0)
    # mesa com prato vazio (o bolo sumiu)
    caixa((0.75, 0.55, 0.07), (0, 0.55, 0.62), "#7B5035")
    for lx in (-0.31, 0.31):
        for ly in (0.34, 0.76):
            caixa((0.07, 0.07, 0.58), (lx, ly, 0.30), "#7B5035")
    caixa((0.42, 0.36, 0.03), (0, 0.52, 0.67), "#FFFFFF", borda=0.012)
    for dx, dy in ((-0.08, 0.02), (0.06, -0.05), (0.02, 0.09)):
        caixa((0.04, 0.04, 0.025), (dx, 0.52 + dy, 0.695), "#5A2E1B", borda=0.008)
    # planta
    caixa((0.36, 0.36, 0.40), (1.72, 1.25, 0.20), "#C46A45", borda=0.06)
    for dx, z, s in ((0, 0.66, 0.42), (-0.12, 0.95, 0.30), (0.10, 1.12, 0.24)):
        caixa((s, s, s), (1.72 + dx, 1.25, z), "#3C8D4E", borda=0.10)


def configurar(linha):
    cena = bpy.context.scene
    cena.render.engine = "CYCLES"
    cena.cycles.device = "CPU"
    cena.cycles.samples = 16
    cena.cycles.use_denoising = True
    cena.cycles.max_bounces = 4
    cena.render.use_persistent_data = True
    cena.render.resolution_x = linha["largura"]
    cena.render.resolution_y = linha["altura"]
    cena.render.image_settings.file_format = "PNG"
    cena.view_settings.view_transform = "Standard"

    mundo = bpy.data.worlds.new("mundo")
    mundo.use_nodes = True
    fundo = mundo.node_tree.nodes["Background"]
    fundo.inputs["Color"].default_value = (0.75, 0.80, 0.90, 1)
    fundo.inputs["Strength"].default_value = 0.55
    cena.world = mundo

    sol = bpy.data.lights.new("sol", "SUN")
    sol.energy = 2.2
    sol.angle = 0.25
    o = junta_luz("sol", sol, (0, 0, 4))
    o.rotation_euler = (math.radians(48), math.radians(-28), 0)
    area = bpy.data.lights.new("preenchimento", "AREA")
    area.energy = 45
    area.size = 2.5
    o = junta_luz("preenchimento", area, (1.8, -3.0, 2.6))
    o.rotation_euler = (math.radians(68), math.radians(28), 0)

    cam = bpy.data.cameras.new("camera")
    cam.lens = 50
    cam.sensor_fit = "VERTICAL"
    cam.sensor_height = 36
    camera = junta_luz("camera", cam, (0, -6.4, 1.45))
    camera.rotation_euler = (math.radians(90), 0, 0)
    cena.camera = camera
    return cena, camera


def junta_luz(nome, dados, local):
    o = bpy.data.objects.new(nome, dados)
    bpy.context.scene.collection.objects.link(o)
    o.location = local
    return o


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    saida, modo = Path(args[0]), args[1]
    linha = json.loads((saida / "linha_do_tempo.json").read_text(encoding="utf-8"))
    fichas = json.loads((RAIZ / "assets/personagens.json").read_text(encoding="utf-8"))

    bpy.ops.wm.read_factory_settings(use_empty=True)
    cena, camera = configurar(linha)
    cenario_sala()
    elenco = {p["id"]: Personagem(fichas[p["id"]], p["x"]) for p in linha["personagens"]}

    fps = linha["fps"]
    total = math.ceil(linha["duracao"] * fps)
    if modo == "previa":
        quadros = [int((f["inicio"] + f["fim"]) / 2 * fps) for f in linha["falas"]]
    else:
        quadros = range(total)
    pasta = saida / ("previa" if modo == "previa" else "quadros")
    pasta.mkdir(exist_ok=True)

    inicio = time.time()
    plano = None
    for n, q in enumerate(quadros):
        t = q / fps
        atual = next((f for f in linha["falas"] if f["inicio"] <= t < f["fim"]), None)
        for pid, p in elenco.items():
            p.posar(t, atual if atual and atual["quem"] == pid else None)

        # nas pausas a câmera mantém o último enquadramento
        if atual:
            plano = atual
        if plano and plano.get("camera") == "close":
            camera.location = (elenco[plano["quem"]].x * 0.9, -3.5, 1.55)
        else:
            camera.location = (0, -6.4, 1.45)

        nome = n if modo == "previa" else q
        cena.render.filepath = str(pasta / f"{nome:05}.png")
        bpy.ops.render.render(write_still=True)
        media = (time.time() - inicio) / (n + 1)
        print(f"QUADRO {n + 1}/{len(quadros)} - média {media:.1f} s", flush=True)


main()

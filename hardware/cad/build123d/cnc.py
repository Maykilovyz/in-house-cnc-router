"""Modelo paramétrico da CNC em build123d (versão v02, com as 6 correções aprovadas).

Rodar:  python cnc.py            -> gera saida/cnc.step, saida/cnc.stl
        python render.py         -> gera vista-3d.png
Ver:    abra o .step no FreeCAD/Fusion, ou use o ocp_vscode (show(maquina)).

Todas as medidas em mm. Origem: canto da base, no chão.
X = ao longo do pórtico (largura 2,20 m) | Y = ao longo da base (6,10 m) | Z = altura.
Mude os valores em P e rode de novo.
"""
from dataclasses import dataclass
from pathlib import Path
from build123d import *


@dataclass
class Parametros:
    # base
    comprimento: float = 6100      # Y
    largura: float = 2200          # X
    altura_mesa: float = 700       # topo do quadro de cima, sem pés niveladores
    tubo: float = 100              # metalon 100 x 100 x 3
    parede: float = 3
    pes_por_lado: int = 7          # 4 do v01 + 3 (correção 3)
    passo_apoios: float = 500      # travessas da mesa (correção 1)
    apoio_l: float = 50            # travessa 100 x 50 em pé
    apoio_h: float = 100
    travessas_baixo: int = 2       # A CONFIRMAR
    mdf: float = 18
    # guias e patins HIWIN HGR20 / HGW20CC
    guia_l: float = 20
    guia_h: float = 17.5
    patim_c: float = 77.5          # correção 5 (medir a peça)
    patim_l: float = 63
    altura_conj: float = 30        # base da guia até topo do patim
    folga_ponta_y: float = 50      # correção 4
    barra_chata_h: float = 0       # barra chata sob a guia (ainda não definida)
    # pórtico
    chapa_lado: tuple = (300, 170, 10)   # Y x X x espessura
    lateral_h: float = 150
    tubos_ponte: int = 2           # correção 2
    recuo_guia_x: float = 10       # correção 6
    # eixo Z
    placa_z: tuple = (300, 300, 10)      # largura x altura x espessura
    curso_z: float = 150
    spindle_d: float = 80
    spindle_c: float = 220
    # posição do pórtico e do carro (para a vista)
    pos_y: float = 3050
    pos_x: float = 1100


P = Parametros()


def tubo_quadrado(comp, eixo="X", t=None, e=None):
    """Tubo quadrado oco, alinhado com o eixo pedido, começando na origem."""
    t = t or P.tubo
    e = e or P.parede
    sec = Rectangle(t, t) - Rectangle(t - 2 * e, t - 2 * e)
    solido = extrude(Plane.YZ * sec, comp)          # ao longo de X
    if eixo == "Y":
        solido = solido.rotate(Axis.Z, 90)
    elif eixo == "Z":
        solido = solido.rotate(Axis.Y, -90)
    return solido


def caixa(x, y, z, pos):
    return Box(x, y, z, align=(Align.MIN, Align.MIN, Align.MIN)).moved(Location(pos))


def quadro(z0):
    """Quadro retangular: 2 longarinas (Y) + 2 fechamentos (X). Centro do tubo em t/2."""
    t, L, W = P.tubo, P.comprimento, P.largura
    pecas = []
    for x in (t / 2, W - t / 2):                    # longarinas entre os fechamentos
        pecas.append(tubo_quadrado(L - 2 * t, "Y").moved(Location((x, t, z0 + t / 2))))
    for y in (t / 2, L - t / 2):                    # fechamentos
        pecas.append(tubo_quadrado(W, "X").moved(Location((0, y, z0 + t / 2))))
    return pecas


def base():
    t, L, W, H = P.tubo, P.comprimento, P.largura, P.altura_mesa
    z_cima = H - t
    pecas = quadro(0) + quadro(z_cima)
    # pés: entre o quadro de baixo e o de cima
    alt_pe = z_cima - t
    for i in range(P.pes_por_lado):
        y = t / 2 + i * (L - t) / (P.pes_por_lado - 1)
        for x in (t / 2, W - t / 2):
            pecas.append(tubo_quadrado(alt_pe, "Z").moved(Location((x, y, t))))
    # travessas do quadro de baixo
    for i in range(1, P.travessas_baixo + 1):
        y = i * L / (P.travessas_baixo + 1)
        pecas.append(tubo_quadrado(W - 2 * t, "X").moved(Location((t, y, t / 2))))
    # apoios da mesa a cada 0,5 m (topo rente ao quadro de cima)
    n = int((L - 2 * t) // P.passo_apoios)
    for i in range(1, n + 1):
        y = t + i * (L - 2 * t) / (n + 1) - P.apoio_l / 2
        pecas.append(caixa(W - 2 * t, P.apoio_l, P.apoio_h, (t, y, H - P.apoio_h)))
    return pecas


def mesa():
    t = P.tubo
    return [caixa(P.largura - 2 * t, P.comprimento - 2 * t, P.mdf,
                  (t, t, P.altura_mesa))]


def guias_y():
    t, L = P.tubo, P.comprimento
    z = P.altura_mesa + P.barra_chata_h
    comp = L - 2 * P.folga_ponta_y
    return [caixa(P.guia_l, comp, P.guia_h, (x - P.guia_l / 2, P.folga_ponta_y, z))
            for x in (t / 2, P.largura - t / 2)]


def patim(pos):
    return caixa(P.patim_l, P.patim_c, P.altura_conj - P.guia_h + 4, pos)


def portico():
    t, W = P.tubo, P.largura
    cy, cx, ce = P.chapa_lado
    z_guia = P.altura_mesa + P.barra_chata_h
    z_patim = z_guia + 4
    z_chapa = z_guia + P.altura_conj
    pecas = []
    for x in (t / 2, W - t / 2):
        for dy in (-cy / 4, cy / 4):                       # 2 patins por lado
            pecas.append(patim((x - P.patim_l / 2, P.pos_y + dy - P.patim_c / 2, z_patim)))
        pecas.append(caixa(cx, cy, ce, (x - cx / 2, P.pos_y - cy / 2, z_chapa)))
        pecas.append(tubo_quadrado(P.lateral_h, "Z").moved(
            Location((x, P.pos_y, z_chapa + ce))))
    z_ponte = z_chapa + ce + P.lateral_h
    for i in range(P.tubos_ponte):
        pecas.append(tubo_quadrado(W, "X").moved(
            Location((0, P.pos_y, z_ponte + t / 2 + i * t))))
    # guias do X na face da frente (-Y), uma em cada tubo, 10 mm para dentro da borda
    y_face = P.pos_y - t / 2
    guias = []
    for i in range(P.tubos_ponte):
        topo_tubo = z_ponte + (i + 1) * t
        zc = topo_tubo - P.recuo_guia_x - P.guia_l / 2 if i else z_ponte + P.recuo_guia_x + P.guia_l / 2
        guias.append(caixa(W, P.guia_h, P.guia_l, (0, y_face - P.guia_h, zc - P.guia_l / 2)))
    return pecas, guias, z_ponte, y_face


def eixo_z(z_ponte, y_face):
    w, h, e = P.placa_z
    y_carro = y_face - P.altura_conj
    pecas = []
    for zc in (z_ponte + 20, z_ponte + P.tubos_ponte * P.tubo - 20):
        pecas.append(Box(P.patim_c, P.altura_conj - P.guia_h, P.patim_l).moved(
            Location((P.pos_x, y_face - P.guia_h - (P.altura_conj - P.guia_h) / 2, zc))))
    z_placa = z_ponte + P.tubos_ponte * P.tubo - h + 60
    pecas.append(caixa(w, e, h, (P.pos_x - w / 2, y_carro - e, z_placa)))
    # spindle preso na placa do Z, ponta a 5 mm acima do MDF
    y_sp = y_carro - e - P.spindle_d / 2 - 10
    z_ponta = P.altura_mesa + P.mdf + 5
    sp = Cylinder(P.spindle_d / 2, P.spindle_c, align=(Align.CENTER, Align.CENTER, Align.MIN))
    pecas.append(sp.moved(Location((P.pos_x, y_sp, z_ponta + 40))))
    pecas.append(Cylinder(6, 40, align=(Align.CENTER, Align.CENTER, Align.MIN))
                 .moved(Location((P.pos_x, y_sp, z_ponta))))
    # motor do Z (NEMA 23, 57 mm) em cima da placa
    pecas.append(caixa(57, 57, 100, (P.pos_x - 28.5, y_sp - 28.5, z_placa + h)))
    return pecas


def montar():
    pecas_p, guias_x, z_ponte, y_face = portico()
    grupos = {
        "base": base(), "mesa": mesa(), "guias_y": guias_y(),
        "portico": pecas_p, "guias_x": guias_x, "eixo_z": eixo_z(z_ponte, y_face),
    }
    cores = {"base": "gray", "mesa": "burlywood", "guias_y": "silver",
             "portico": "steelblue", "guias_x": "silver", "eixo_z": "orange"}
    filhos = []
    for nome, pecas in grupos.items():
        c = Compound(children=pecas, label=nome)
        c.color = Color(cores[nome])
        filhos.append(c)
    return Compound(children=filhos, label="CNC"), z_ponte


if __name__ == "__main__":
    out = Path(__file__).parent / "saida"
    out.mkdir(exist_ok=True)
    maquina, z_ponte = montar()
    export_step(maquina, out / "cnc.step")
    export_stl(maquina, out / "cnc.stl", tolerance=1, angular_tolerance=0.5)
    bb = maquina.bounding_box()
    print(f"Tamanho total: {bb.size.X:.0f} x {bb.size.Y:.0f} x {bb.size.Z:.0f} mm")
    print(f"Vão livre sob a ponte: {z_ponte - P.altura_mesa:.0f} mm acima da base")

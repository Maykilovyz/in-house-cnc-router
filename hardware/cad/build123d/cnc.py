"""Modelo paramétrico da CNC em build123d, versão v02.

    python cnc.py         gera saida/cnc.step e saida/cnc.glb
    python cnc.py --ver   mostra no visualizador (deixe "python -m ocp_viewer" aberto)
    python conferir.py    procura colisões e confere medidas e cortes

Medidas em mm. X = largura (2200), Y = comprimento (6100), Z = altura.
Origem: canto da base, embaixo do quadro de baixo. A frente do pórtico olha para -Y.
"""
import copy
import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from build123d import (Align, Axis, Box, Color, Compound, Cylinder, Location, Plane,
                       RectangleRounded, export_gltf, export_step, extrude, mirror)


@dataclass
class Parametros:
    # --- posição da máquina (mude para ver os eixos andarem) ---
    pos_x: float = 1100          # centro do carro
    pos_y: float = 2600          # centro do pórtico
    pos_z: float = 100           # 0 = embaixo, curso_z = em cima
    curso_z: float = 150
    # --- base ---
    comprimento: float = 6100
    largura: float = 2200
    altura: float = 700          # sem os pés niveladores
    tubo: float = 100            # metalon 100 x 100 x 3
    parede: float = 3
    pes_por_lado: int = 7
    travessas_com_pe: tuple = (2, 4)   # em quais pés vão as travessas 100x100 (0 a 6)
    apoios_por_vao: int = 3      # tubos 100 x 50 em pé; 3 vãos x 3 = 9
    apoio_parede: float = 2      # SUPOSIÇÃO
    mdf: float = 18              # SUPOSIÇÃO
    barra_l: float = 75          # barra chata do Y: largura é SUPOSIÇÃO
    barra_h: float = 10
    niveladores_h: float = 60    # SUPOSIÇÃO
    # --- guias HGR20 e patins HGW-20CC ---
    guia_x: float = 2000
    guia_y: float = 6000
    guia_z: float = 400          # cortada da barra de 500
    # --- transmissão ---
    raio_pinhao: float = 19.03   # diâmetro primitivo 38,06
    pinhao_l: float = 20         # SUPOSIÇÃO
    motor34_c: float = 150       # SUPOSIÇÃO: comprimento do corpo do 34120
    motor34_eixo: float = 14     # SUPOSIÇÃO: medir
    motor23_c: float = 110       # SUPOSIÇÃO: com o freio
    # --- pórtico e carro ---
    chapa: float = 10
    chapa_lado_x: float = 170
    chapa_lado_y: float = 300
    lateral_h: float = 150
    patins_y: float = 105        # distância do centro do pórtico até cada patim
    motor_y: float = 98          # do centro do pórtico até o motor do Y
    guia_x_borda: float = 10
    patins_x: float = 65
    motor_x: float = 155         # do centro do carro até o motor do X
    calco_z: float = 15          # abre 45 mm para o fuso e os mancais BK12/BF12
    patins_z: float = 70
    # --- spindle: medidas do corpo são SUPOSIÇÃO ---
    spindle_l: float = 90
    spindle_p: float = 105
    spindle_h: float = 245
    fresa_fora: float = 30


P = Parametros()

CORES = {"tubo": (.42, .47, .52), "apoio": (.60, .65, .70), "mdf": (.80, .62, .40),
         "chapa": (.13, .38, .66), "guia": (.82, .84, .86), "patim": (.16, .62, .42),
         "transm": (.88, .55, .10), "motor": (.12, .12, .14), "spindle": (.75, .16, .14)}


# ------------------------------------------------------------------ formas
def nomear(forma, nome, cor):
    forma.label, forma.color = nome, Color(*CORES[cor])
    return forma


def bloco(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(
        Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def cil(d, c0, c1, a, b, eixo="Z"):
    """Cilindro de c0 a c1 no eixo pedido. (a, b) são as outras duas coordenadas."""
    c = Cylinder(d / 2, c1 - c0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if eixo == "Z":
        return c.moved(Location((a, b, c0)))
    return c.rotate(Axis.X, -90).moved(Location((a, c0, b)))   # eixo Y: a = x, b = z


@lru_cache(maxsize=None)
def _tubo(comp, eixo, larg, alt, par):
    raio = 2 * par
    s = RectangleRounded(larg, alt, raio) - RectangleRounded(larg - 2 * par, alt - 2 * par, raio - par)
    plano = {"X": Plane.YZ, "Y": Plane.XZ, "Z": Plane.XY}[eixo]
    return extrude(plano * s, comp / 2, both=True)


def tubo(comp, eixo, centro, larg=None, alt=None, par=None):
    s = _tubo(comp, eixo, larg or P.tubo, alt or P.tubo, par or P.parede)
    return copy.copy(s).moved(Location(centro))


# Guia e patim deitados no plano XY: guia ao longo de Y, base em z = 0.
@lru_cache(maxsize=None)
def _guia(comp):
    g = Box(20, comp, 17.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for s in (-1, 1):                              # canais das esferas
        g -= Box(3, comp, 5).moved(Location((s * 9.5, 0, 10)))
    return g


@lru_cache(maxsize=None)
def _patim():
    p = bloco(-31.5, 31.5, -25, 25, 20, 30) + bloco(-22, 22, -38.75, 38.75, 4.6, 29)
    p -= bloco(-10.5, 10.5, -40, 40, 0, 18)
    for x in (-26.5, 26.5):
        for y in (-20, 20):
            p -= cil(5, 15, 31, x, y)              # rosca M6
    return p


# Posição das guias: deitada (Y), na face da frente da ponte (X) e em pé (Z).
def na_ponte(x, y, z):       # base encostada na face, patim aponta para -Y
    return Plane((x, y, z), x_dir=(0, 0, 1), z_dir=(0, -1, 0)).location


def em_pe(x, y, z, sentido):  # guia vertical; sentido = para onde o patim aponta
    return Plane((x, y, z), x_dir=(1, 0, 0), z_dir=(0, sentido, 0)).location


def espelhar(pecas):
    """Copia as peças do lado esquerdo para o direito."""
    saida = []
    for p in pecas:
        m = mirror(p, Plane.YZ.offset(P.largura / 2))
        m.label, m.color = p.label.replace("esq", "dir"), p.color
        saida.append(m)
    return saida


# ------------------------------------------------------------------ alturas
class Z:
    """Alturas calculadas a partir dos parâmetros."""
    def __init__(s):
        s.guia_y = P.altura + P.barra_h
        s.chapa = s.guia_y + 30
        s.lateral = s.chapa + P.chapa
        s.ponte = s.lateral + P.lateral_h
        s.topo_ponte = s.ponte + 2 * P.tubo
        s.guia_x1 = s.ponte + P.guia_x_borda + 10
        s.guia_x2 = s.topo_ponte - P.guia_x_borda - 10
        s.mesa = P.altura + P.mdf
        s.fuso = s.ponte                            # ponta de baixo do fuso de 300
        s.suporte_motor = s.fuso + 315
        s.patim_z1 = s.ponte + 100                  # não cobrem os parafusos dos patins do X
        s.patim_z2 = s.guia_x2 + 70.5
        s.ponta = s.mesa - 3 + P.pos_z              # embaixo, a fresa entra 3 mm no MDF


def pes_y():
    a, b = P.tubo * 1.5, P.comprimento - P.tubo * 1.5
    n = P.pes_por_lado
    return [a + i * (b - a) / (n - 1) for i in range(n)]


# ------------------------------------------------------------------ conjuntos
def base():
    t, L, W, H = P.tubo, P.comprimento, P.largura, P.altura
    r = []
    for nome, z in (("baixo", t / 2), ("cima", H - t / 2)):
        for lado, x in (("esq", t / 2), ("dir", W - t / 2)):
            r.append(nomear(tubo(L - 2 * t, "Y", (x, L / 2, z)), f"longarina {nome} {lado}", "tubo"))
        for i, y in enumerate((t / 2, L - t / 2), 1):
            r.append(nomear(tubo(W, "X", (W / 2, y, z)), f"fechamento {nome} {i}", "tubo"))
        for i in P.travessas_com_pe:
            r.append(nomear(tubo(W - 2 * t, "X", (W / 2, pes_y()[i], z)), f"travessa {nome} {i}", "tubo"))
    for i, y in enumerate(pes_y(), 1):
        for lado, x in (("esq", t / 2), ("dir", W - t / 2)):
            r.append(nomear(tubo(H - 2 * t, "Z", (x, y, H / 2)), f"pe {i} {lado}", "tubo"))
            niv = cil(80, -P.niveladores_h, -P.niveladores_h + 12, x, y) + cil(16, -P.niveladores_h, 0, x, y)
            r.append(nomear(niv, f"nivelador {i} {lado}", "motor"))
    return r


def mesa():
    t, L, W = P.tubo, P.comprimento, P.largura
    r = []
    eixos = [t / 2] + [pes_y()[i] for i in P.travessas_com_pe] + [L - t / 2]
    n = 0
    for a, b in zip(eixos, eixos[1:]):
        for k in range(1, P.apoios_por_vao + 1):
            n += 1
            y = a + k * (b - a) / (P.apoios_por_vao + 1)
            r.append(nomear(tubo(W - 2 * t, "X", (W / 2, y, P.altura - 50), 50, 100, P.apoio_parede),
                            f"apoio {n}", "apoio"))
    r.append(nomear(bloco(t, W - t, t, L - t, P.altura, P.altura + P.mdf), "mdf", "mdf"))
    return r


def eixo_y():
    z, L = Z(), P.comprimento
    y0 = (L - P.guia_y) / 2
    x = P.tubo / 2
    r = [nomear(bloco(0, P.barra_l, y0, L - y0, P.altura, z.guia_y), "barra chata esq", "chapa")]
    for i in range(3):       # dentes simplificados: a barra vai até a linha primitiva
        a = y0 + i * P.guia_y / 3
        r.append(nomear(bloco(1.5, 17, a, a + P.guia_y / 3, z.guia_y, z.guia_y + 17),
                        f"cremalheira Y{i + 1} esq", "transm"))
    r += espelhar(r)
    # emendas desencontradas: 4 + 2 m de um lado, 2 + 4 m do outro
    for lado, xg, cortes in (("esq", x, (4000, 2000)), ("dir", P.largura - x, (2000, 4000))):
        a = y0
        for c in cortes:
            g = copy.copy(_guia(c)).moved(Location((xg, a + c / 2, z.guia_y)))
            r.append(nomear(g, f"guia Y {c / 1000:.0f} m {lado}", "guia"))
            a += c
    return r


def motor34(eixo_c):
    """NEMA 34 com a face em z = 0, corpo para +Z e eixo para -Z."""
    m = bloco(-43, 43, -43, 43, 0, P.motor34_c) + cil(73, -2, 0, 0, 0) + cil(P.motor34_eixo, -eixo_c, 0, 0, 0)
    for x in (-34.8, 34.8):
        for y in (-34.8, 34.8):
            m -= cil(6.5, -1, 12, x, y)
    return m


def furo_escareado(x, y, z0, z1):
    """Passagem M6 com rebaixo em cima, para a cabeça não sobrar."""
    return cil(6.6, z0 - 1, z1 + 1, x, y) + cil(12.5, z1 - 4, z1 + 1, x, y)


def portico():
    z, py, x = Z(), P.pos_y, P.tubo / 2
    cx = 1.5 - P.raio_pinhao                        # centro do pinhão do Y
    r = []
    chapa = bloco(100 - P.chapa_lado_x, 100, py - P.chapa_lado_y / 2, py + P.chapa_lado_y / 2,
                  z.chapa, z.lateral)
    ym = py + P.motor_y
    for s in (-1, 1):                               # rasgos: regulam a folga do pinhão em ±2 mm
        chapa -= cil(73.5, z.chapa - 1, z.lateral + 1, cx + 2 * s, ym)
        for a in (-34.8, 34.8):
            for b in (-34.8, 34.8):
                chapa -= cil(6.6, z.chapa - 1, z.lateral + 1, cx + a + 2 * s, ym + b)
        yp = py + s * P.patins_y
        for a in (-26.5, 26.5):
            for b in (-20, 20):
                chapa -= furo_escareado(x + a, yp + b, z.chapa, z.lateral)
        r.append(nomear(copy.copy(_patim()).moved(Location((x, yp, z.guia_y))),
                        f"patim Y {'frente' if s < 0 else 'tras'} esq", "patim"))
    r.append(nomear(chapa, "chapa lateral esq", "chapa"))
    r.append(nomear(tubo(P.lateral_h, "Z", (x, py, z.lateral + P.lateral_h / 2)), "lateral esq", "tubo"))
    r.append(nomear(motor34(38).moved(Location((cx, ym, z.lateral))), "motor Y esq", "motor"))
    pin = cil(2 * P.raio_pinhao, z.guia_y + 2, z.guia_y + 2 + P.pinhao_l, cx, ym)
    pin -= cil(P.motor34_eixo, z.guia_y, z.chapa, cx, ym)
    r.append(nomear(pin, "pinhao Y esq", "transm"))
    r += espelhar(r)
    W, face = P.largura, py - P.tubo / 2
    for i, nome in enumerate(("baixo", "cima")):
        r.append(nomear(tubo(W, "X", (W / 2, py, z.ponte + P.tubo * (i + .5))), f"ponte {nome}", "tubo"))
    for nome, zg in (("baixo", z.guia_x1), ("cima", z.guia_x2)):
        r.append(nomear(copy.copy(_guia(P.guia_x)).moved(na_ponte(W / 2, face, zg)), f"guia X {nome}", "guia"))
    # a cremalheira é deslocada para o lado do motor do X, senão o pinhão sai dela no fim do curso
    a = W - P.guia_x
    r.append(nomear(bloco(a, W, face, face + 17, z.topo_ponte, z.topo_ponte + 15.5), "cremalheira X", "transm"))
    return r


def carro():
    """Carro do X: anda na ponte e segura fuso, motor do Z e patins do Z."""
    z, x, face = Z(), P.pos_x, P.pos_y - P.tubo / 2
    y1 = face - 30                                  # face de trás da placa
    y0 = y1 - P.chapa
    topo = z.suporte_motor
    r = []
    zm = z.topo_ponte + 15.5 + P.raio_pinhao        # centro do pinhão do X
    xm = x + P.motor_x
    placa = bloco(x - 110, x + 110, y0, y1, z.ponte - 15, topo)
    placa += bloco(x + 105, xm + 65, y0, y1, zm - 43, topo)
    placa -= bloco(xm - 45, xm + 45, y0 - 1, y1 + 1, zm - 50, zm + 47)
    for zg in (z.guia_x1, z.guia_x2):
        for s in (-1, 1):
            r.append(nomear(copy.copy(_patim()).moved(na_ponte(x + s * P.patins_x, face, zg)),
                            f"patim X {'baixo' if zg == z.guia_x1 else 'cima'} {s:+d}", "patim"))
            for a in (-20, 20):
                for b in (-26.5, 26.5):
                    placa -= cil(6.6, y0 - 1, y1 + 1, x + s * P.patins_x + a, zg + b, "Y")
    yc = y0 - P.calco_z
    for zp in (z.patim_z1, z.patim_z2):
        for s in (-1, 1):
            xp = x + s * P.patins_z
            calco = bloco(xp - 31.5, xp + 31.5, yc, y0, zp - 38.75, zp + 38.75)
            for a in (-26.5, 26.5):
                for b in (-20, 20):
                    f = cil(6.6, yc - 1, y1 + 1, xp + a, zp + b, "Y")
                    placa, calco = placa - f, calco - f
            nome = f"{'baixo' if zp == z.patim_z1 else 'cima'} {s:+d}"
            r.append(nomear(calco, f"calco Z {nome}", "chapa"))
            # o patim fica parado; a guia, presa na placa móvel, corre dentro dele
            r.append(nomear(copy.copy(_patim()).moved(em_pe(xp, yc - 30, zp, 1)), f"patim Z {nome}", "patim"))
    r.append(nomear(placa, "placa do carro", "chapa"))
    # motor do X recuado, para o eixo alcançar a cremalheira
    sup = bloco(xm - 47, xm + 65, face - 15, face - 5, zm - 42, topo) - cil(73.5, face - 16, face, xm, zm, "Y")
    calco = bloco(xm - 45, xm + 65, y1, face - 15, zm + 47, topo)
    r.append(nomear(sup, "suporte motor X", "chapa"))
    r.append(nomear(calco, "calco motor X", "chapa"))
    r.append(nomear(motor34(33).moved(Plane((xm, face - 15, zm), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location),
                    "motor X", "motor"))
    pin = cil(2 * P.raio_pinhao, face, face + P.pinhao_l, xm, zm, "Y")
    pin -= cil(P.motor34_eixo, face - 1, face + P.pinhao_l + 1, xm, zm, "Y")
    r.append(nomear(pin, "pinhao X", "transm"))
    # fuso 1605 de 300 mm, com BK12 em cima e BF12 embaixo
    yf, f = y0 - 25, z.fuso
    r.append(nomear(cil(16, f + 11, f + 246, x, yf) + cil(10, f, f + 300, x, yf), "fuso 1605", "transm"))
    for nome, a, b in (("BF12", f + 3, f + 23), ("BK12", f + 260, f + 285)):
        r.append(nomear(bloco(x - 30, x + 30, y0 - 43, y0, a, b) - cil(16, a - 1, b + 1, x, yf), nome, "motor"))
    s_m = topo
    sup = bloco(x - 30, x + 30, yf - 29, y1, s_m, s_m + P.chapa) - cil(38.5, s_m - 1, s_m + 11, x, yf)
    r.append(nomear(sup, "suporte motor Z", "chapa"))
    m = bloco(x - 28.5, x + 28.5, yf - 28.5, yf + 28.5, s_m + 10, s_m + 10 + P.motor23_c)
    m += cil(6.35, s_m - 11, s_m + 10, x, yf)
    r.append(nomear(m, "motor Z com freio", "motor"))
    ac = cil(25, f + 287, f + 312, x, yf) - cil(10, f + 286, f + 301, x, yf) - cil(6.35, f + 300, f + 313, x, yf)
    r.append(nomear(ac, "acoplamento Z", "transm"))
    return r


def spindle():
    """Parte que sobe e desce: placa móvel, guias do Z, castanha, spindle e fresa."""
    z, x = Z(), P.pos_x
    y0_carro = P.pos_y - P.tubo / 2 - 30 - P.chapa
    y1 = y0_carro - P.calco_z - 30                  # face de trás da placa móvel
    y0 = y1 - P.chapa
    corpo = z.ponta + P.fresa_fora + 45             # base do corpo do spindle
    zb = z.ponte - 100 + P.pos_z                    # base da placa móvel e das guias
    r = []
    placa = bloco(x - 105, x + 105, y0, y1, zb, zb + P.guia_z)
    # janela para o motor do Z quando a placa sobe
    placa -= bloco(x - 35, x + 35, y0 - 1, y1 + 1,
                   z.suporte_motor - P.curso_z - 5 + P.pos_z, zb + P.guia_z + 1)
    r.append(nomear(placa, "placa movel do Z", "chapa"))
    for s in (-1, 1):
        g = copy.copy(_guia(P.guia_z)).moved(em_pe(x + s * P.patins_z, y1, zb + P.guia_z / 2, 1))
        r.append(nomear(g, f"guia Z {s:+d}", "guia"))
    zc, yf = z.fuso + 55 + P.pos_z, y0_carro - 25
    cast = bloco(x - 26, x + 26, y1, y1 + 40, zc - 20, zc + 20) - cil(16, zc - 21, zc + 21, x, yf)
    r.append(nomear(cast, "castanha e suporte", "transm"))
    ys = y0 - P.spindle_p / 2
    sp = bloco(x - P.spindle_l / 2, x + P.spindle_l / 2, y0 - P.spindle_p, y0, corpo, corpo + P.spindle_h)
    sp += cil(50, corpo - 15, corpo, x, ys)
    r.append(nomear(sp, "spindle", "spindle"))
    r.append(nomear(cil(34, corpo - 45, corpo - 15, x, ys), "porca ER20", "guia"))
    r.append(nomear(cil(3, z.ponta, corpo - 45, x, ys), "fresa 3 mm", "guia"))
    return r


CONJUNTOS = {"base": base, "mesa": mesa, "eixo_y": eixo_y, "portico": portico,
             "carro_x": carro, "eixo_z": spindle}


def montar():
    return Compound(label="CNC", children=[Compound(label=n, children=f()) for n, f in CONJUNTOS.items()])


if __name__ == "__main__":
    cnc = montar()
    if "--ver" in sys.argv:
        from ocp_viewer import show
        show(cnc)
    else:
        saida = Path(__file__).parent / "saida"
        saida.mkdir(exist_ok=True)
        export_step(cnc, saida / "cnc.step")
        export_gltf(cnc, saida / "cnc.glb", binary=True, linear_deflection=.3, angular_deflection=.3)
        print("Pronto:", saida)

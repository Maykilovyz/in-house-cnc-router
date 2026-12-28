"""Confere o modelo: colisões nos extremos dos eixos, cursos, medidas e cortes."""
import sys
from collections import Counter
from itertools import combinations, product

import cnc
from cnc import P, Z


def cruza(a, b):
    return all(min(tuple(a.max)[i], tuple(b.max)[i]) - max(tuple(a.min)[i], tuple(b.min)[i]) > .01
               for i in range(3))


def volume(a, b):
    r = a & b
    if r is None:
        return 0
    return r.volume if hasattr(r, "volume") else sum(s.volume for s in r)


def colisoes(grupos, mesmos):
    """mesmos=True compara também peças do mesmo conjunto."""
    itens = [(g, p, p.bounding_box()) for g, ps in grupos.items() for p in ps]
    ruins = []
    for (ga, a, ba), (gb, b, bb) in combinations(itens, 2):
        if (mesmos or ga != gb) and cruza(ba, bb):
            v = volume(a, b)
            if v > 1:
                ruins.append(f"{a.label} x {b.label}: {v:.0f} mm3")
    return ruins


W, L = P.largura, P.comprimento
borda_x = (W - P.guia_x) / 2 + P.patins_x + 38.75
borda_y = (L - P.guia_y) / 2 + P.patins_y + 38.75
FIM_X, FIM_Y = (borda_x, W - borda_x), (borda_y, L - borda_y)

fixos = {n: cnc.CONJUNTOS[n]() for n in ("base", "mesa", "eixo_y")}
erros = 0
for i, (x, y, z) in enumerate([(W / 2, L / 2, P.curso_z / 2), *product(FIM_X, FIM_Y, (0, P.curso_z))]):
    P.pos_x, P.pos_y, P.pos_z = x, y, z
    g = {**fixos, **{n: cnc.CONJUNTOS[n]() for n in ("portico", "carro_x", "eixo_z")}}
    ruins = colisoes(g, mesmos=(i == 0))
    if z == 0:      # embaixo, a fresa entra 3 mm no MDF de propósito
        ruins = [r for r in ruins if r != "mdf x fresa 3 mm: 21 mm3"]
    erros += len(ruins)
    print(f"X{x:.0f} Y{y:.0f} Z{z:.0f}: {'sem colisão' if not ruins else ruins}")
    # pinhões e patins precisam continuar apoiados
    por_nome = {p.label: p.bounding_box() for ps in g.values() for p in ps}
    dentro = lambda a, b, e: getattr(b.min, e) - .01 <= getattr(a.min, e) and getattr(a.max, e) <= getattr(b.max, e) + .01
    pares = [("patim X baixo +1", "guia X baixo", "X"), ("patim X baixo -1", "guia X baixo", "X"),
             ("patim Z cima +1", "guia Z +1", "Z"), ("patim Z baixo +1", "guia Z +1", "Z"),
             ("pinhao X", "cremalheira X", "X")]
    for a, b, e in pares:
        if not dentro(por_nome[a], por_nome[b], e):
            erros += 1
            print(f"  SAIU DO APOIO: {a} em {b}")

P.pos_x, P.pos_y, P.pos_z = W / 2, L / 2, 0
todas = {**fixos, **{n: cnc.CONJUNTOS[n]() for n in ("portico", "carro_x", "eixo_z")}}
bb = [p.bounding_box() for ps in todas.values() for p in ps]
z = Z()
print(f"\nLargura total: {max(b.max.X for b in bb) - min(b.min.X for b in bb):.0f} mm")
print(f"Topo com o Z embaixo: {max(b.max.Z for b in bb):.0f} mm; com o Z em cima: "
      f"{max(z.ponte - 100 + P.curso_z + P.guia_z, z.suporte_motor + 10 + P.motor23_c):.0f} mm (sem niveladores)")
print(f"Vão sob a ponte: {z.ponte - P.altura:.0f} mm acima da base, {z.ponte - z.mesa:.0f} mm acima do MDF")
print(f"Curso máximo, sem batentes: X {FIM_X[1] - FIM_X[0]:.0f}, Y {FIM_Y[1] - FIM_Y[0]:.0f}, Z {P.curso_z:.0f} mm")
fy = [y - P.tubo / 2 - 30 - 2 * P.chapa - P.calco_z - 30 - P.spindle_p / 2 for y in FIM_Y]
print(f"A fresa alcança: X {FIM_X[0]:.0f} a {FIM_X[1]:.0f}, Y {fy[0]:.0f} a {fy[1]:.0f}")

cortes, apoios = Counter(), Counter()
for ps in todas.values():
    for p in ps:
        n = p.label.split()[0]
        if n in ("longarina", "fechamento", "travessa", "pe", "lateral", "ponte", "apoio"):
            (apoios if n == "apoio" else cortes)[(n, round(max(tuple(p.bounding_box().size))))] += 1
print("\nMetalon 100x100:", dict(cortes))
print(f"  total {sum(c * q for (_, c), q in cortes.items()) / 1000:.1f} m")
print("Tubo 100x50:", dict(apoios), f"total {sum(c * q for (_, c), q in apoios.items()) / 1000:.1f} m")
ys = sorted([P.tubo / 2, L - P.tubo / 2] + [cnc.pes_y()[i] for i in P.travessas_com_pe]
            + [p.center().Y for p in todas["mesa"] if p.label.startswith("apoio")])
print(f"Maior distância entre apoios da mesa: {max(b - a for a, b in zip(ys, ys[1:])):.0f} mm")
print("\nRESULTADO:", "OK" if not erros else f"{erros} problema(s)")
sys.exit(bool(erros))

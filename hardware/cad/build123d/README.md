# Modelo 3D em build123d

A máquina inteira escrita em Python com [build123d](https://build123d.readthedocs.io/en/latest/). Cada peça sai de uma medida em `Parametros`, no início de [`cnc.py`](cnc.py): mudou o número, rodou de novo, o modelo todo se ajusta.

![Vista 3D da base com o pórtico e o eixo Z](vista-3d.png)

*Na imagem, a mesa de MDF está escondida para mostrar a estrutura.*

## Como usar

```bash
pip install -r requirements.txt
python cnc.py      # gera saida/cnc.step e saida/cnc.stl
python render.py   # gera vista-3d.png
```

O `cnc.step` abre no FreeCAD, Fusion, SolidWorks e outros programas, com as peças separadas por grupo e cor.

## O que já está modelado (versão v02)

Já entram as **6 correções aprovadas em 2026-12-17**:

| Grupo | Conteúdo |
|---|---|
| Base | 2 quadros de metalon 100 × 100 × 3, **7 pés por lado**, 2 travessas embaixo, **11 apoios da mesa a cada 0,5 m** |
| Mesa | MDF de 18 mm |
| Guias do Y | HGR20 em cima das longarinas, **a 50 mm de cada ponta** |
| Pórtico | 2 patins por lado (**77,5 mm**), chapas de 300 × 170 × 10, laterais de 150 mm, **ponte de dois tubos** |
| Guias do X | Uma em cada tubo da ponte, **10 mm para dentro da borda** |
| Eixo Z | Patins, placa de 300 × 300 × 10, spindle de Ø80 e motor NEMA 23 com freio (formas simples) |

Resultado: **2270 × 6100 × 1250 mm** no total e **190 mm** de vão livre sob a ponte.

## Medidas que ainda são suposições

Confira e me passe os valores reais:

- Quantidade de travessas do quadro de baixo (`travessas_baixo = 2`)
- Altura da barra chata sob as guias (`barra_chata_h = 0`)
- Tamanho real do patim HGW-20CC: medir a peça
- Diâmetro e comprimento do spindle
- Tamanho dos apoios da mesa (100 × 50 mm em pé)

## Falta modelar

- [ ] Cremalheiras e pinhões do X e do Y
- [ ] Suportes dos motores do Y e o motor do X
- [ ] Fuso 1605 e guias do Z
- [ ] Pés niveladores, sensores, esteiras e proteções

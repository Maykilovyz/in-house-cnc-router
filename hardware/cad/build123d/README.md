# Modelo 3D em build123d

A máquina escrita em Python com [build123d](https://build123d.readthedocs.io/en/latest/). As medidas ficam em `Parametros`, no início de [`cnc.py`](cnc.py): mude o número, rode de novo e o modelo se ajusta.

![Máquina completa](vista-3d.png)

| Pórtico | Carro do X e eixo Z |
|---|---|
| ![Pórtico](vista-portico.png) | ![Carro](vista-carro.png) |

> ⚠️ **Proposta v02: não corte nem solde por ela.** Há medidas supostas, listadas abaixo, e a estrutura precisa da validação do engenheiro.

## Preciso instalar?

- **Só para olhar:** não. Baixe [`saida/cnc.step`](saida/cnc.step) e abra em um CAD, como o FreeCAD ou o Fusion.
- **Para mudar as peças:** sim. É preciso ter o Python e instalar uma vez:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

| Comando | Resultado |
|---|---|
| `.venv/bin/python -m ocp_viewer` | Abre o visualizador; veja em <http://127.0.0.1:3939/viewer> |
| `.venv/bin/python cnc.py --ver` | Mostra a máquina nele (rode em outro terminal) |
| `.venv/bin/python cnc.py` | Gera o STEP e o GLB |
| `.venv/bin/python conferir.py` | Procura colisões e confere medidas e cortes |
| `blender -b -P render.py -- saida/cnc.glb .` | Refaz as imagens; precisa do Blender |

Para ver os eixos andarem, mude `pos_x`, `pos_y` e `pos_z`.

## Resultado da conferência

Sem colisão entre as peças no centro e nos 8 extremos dos eixos.

| Medida | Valor |
|---|---|
| Largura total | **2340 mm**, igual ao desenho v01 |
| Altura | 1335 mm com o Z embaixo e 1350 mm em cima, sem niveladores |
| Vão sob a ponte | 200 mm acima da base, 182 mm acima do MDF |
| Curso, sem descontar batentes e sensores | X **1792**, Y **5712**, Z **150 mm** |
| Metalon 100 × 100 | 52,1 m, igual ao plano de corte |
| Tubo 100 × 50 | 18 m, igual às 3 barras compradas |
| Maior distância entre apoios da mesa | 508 mm |

## O que o modelo mostrou

1. **A cremalheira do X precisa ficar deslocada 100 mm** em relação às guias, para o lado do motor. Centralizada, o pinhão sairia dela no fim do curso.
2. **Os parafusos do patim de trás do Y ficam embaixo do motor.** Use cabeça escareada na chapa lateral.
3. **O motor do X fica recuado** em um suporte, para o eixo alcançar a cremalheira.
4. **O Z precisa de calços de 15 mm** nos patins, porque os mancais BK12 e BF12 têm 43 mm e o patim, só 30 mm.
5. **As guias do Z foram cortadas** de 500 para 400 mm.
6. **O patim do Y passa a 1,5 mm da cremalheira.** Confira com as peças na mão.

O arranjo do carro do X e do Z é uma proposta: não estava no desenho v01.

## Medidas supostas: meça e corrija em `Parametros`

| Peça | Usado |
|---|---|
| Spindle: largura, profundidade e altura do corpo | 90 × 105 × 245 mm |
| Motor 34120: comprimento e eixo | 150 mm e Ø 14 mm |
| Motor do Z com freio: comprimento | 110 mm |
| Pinhão: largura | 20 mm |
| Barra chata do Y | 75 × 10 mm |
| Parede do tubo 100 × 50 | 2 mm |
| MDF da mesa | 18 mm |
| Niveladores | 60 mm |
| Travessas do quadro de baixo | 2 |

Patins, BK12, BF12 e suporte da castanha usam medidas usuais desses modelos: confira com as suas peças.

## Simplificado ou ainda fora

- Dentes de cremalheiras e pinhões: só a linha de contato.
- Furos das guias e da cremalheira, parafusos e soldas.
- Mancais de apoio dos pinhões, sensores, batentes, esteiras, coifa e proteções da NR-12.

---

[← Base e pórtico](../base-e-portico.md) · [CAD](../README.md)

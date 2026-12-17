# Etapa 0: Fundamentos

**Objetivo:** entender o que cada parte da CNC faz antes de escolher peças.

## O que é uma CNC router

É uma máquina que move uma fresa giratória por um caminho programado, removendo material. Ela parte de um bloco ou chapa e retira o que sobra, ao contrário da impressora 3D, que adiciona material.

## O que é ACM

É uma chapa com **duas lâminas finas de alumínio e um núcleo de polietileno**. Isso define o projeto: a fresa precisa cortar metal sem derreter o plástico do meio.

## Do desenho à peça

```mermaid
flowchart LR
    A["CAD<br/>desenho"] --> B["CAM<br/>caminho da fresa"]
    B --> C["G-code<br/>no pendrive"]
    C --> D["DDCS V3.1<br/>lê e gera pulsos"]
    D --> F["Drivers<br/>energia"]
    F --> G["Motores<br/>movimento"]
```

## Os quatro sistemas

| Sistema | Função | Exemplos |
|---|---|---|
| Estrutura | Resistir às forças sem flexionar | Base, pórtico, mesa |
| Movimento | Guiar e deslocar os eixos | Guias, cremalheiras, fuso, motores |
| Controle | Transformar comandos em movimento | DDCS V3.1, drivers, sensores |
| Corte | Remover o material | Spindle, inversor, fresas |

Na prática, dividimos a construção em mecânica, elétrica, mecatrônica e NR-12. Veja [as quatro partes](../maquina/README.md).

## Os eixos neste projeto

- **X:** esquerda e direita, na largura de 2,20 m, ao longo do pórtico.
- **Y:** frente e fundo, no comprimento de 6,10 m; o pórtico inteiro se move.
- **Z:** subida e descida da ferramenta. Z positivo sobe; Z negativo desce em direção à peça.

**Zero da máquina** é a posição fixa encontrada pelos sensores (*homing*). **Zero da peça** é o ponto de origem que você define em cada trabalho.

## G-code essencial

| Comando | Significado |
|---|---|
| `G21` | Medidas em milímetros |
| `G90` / `G91` | Posição absoluta / relativa |
| `G0` | Deslocamento rápido, sem cortar |
| `G1` | Movimento reto com avanço controlado |
| `G2` / `G3` | Arco horário / anti-horário |
| `F1000` | Avanço de 1000 mm/min |
| `M3 S16000` / `M5` | Liga a 16.000 rpm / desliga o spindle |
| `M30` | Fim do programa |

Exemplo:

```gcode
(milimetros, posicao absoluta)
G21 G90
(sobe para a altura segura)
G0 Z5
(vai ate o ponto inicial)
G0 X10 Y10
(entra 1 mm no material)
G1 Z-1 F200
(corta uma linha de 50 mm)
G1 X60 F800
G0 Z5
```

## Três ideias que guiam o projeto

1. **Rigidez vem primeiro.** Motor forte não corrige estrutura que flexiona.
2. **Resolução não é precisão.** Um motor pode dar passos de 0,012 mm e a peça ainda sair errada por folga ou flexão.
3. **O elo mais fraco manda.** Equilibre o projeto em vez de investir tudo em uma peça.

## Só avance quando

- [ ] Souber explicar o caminho do CAD ao motor
- [ ] Souber a diferença entre zero da máquina e zero da peça
- [ ] Entender cada linha do exemplo de G-code

---

[Início](../README.md) · [Etapa 1: Segurança →](01-seguranca.md)

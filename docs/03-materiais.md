# Etapa 3: Lista de materiais

**Objetivo:** comprar certo, na ordem certa.

A lista completa está em [`hardware/lista-de-materiais.csv`](../hardware/lista-de-materiais.csv). É uma proposta provisória, que será trocada pelas peças reais. Item com situação "A definir" ainda não foi confirmado. Ao trocar uma peça, refaça as [contas](02-projeto.md).

## Ordem de compra

1. **Movimento:** guias, patins, cremalheiras, pinhões, redutores e fuso.
2. **Estrutura:** aço, cantoneiras e parafusos, com o CAD já conferido com as peças reais.
3. **Eletrônica:** placa, drivers, motores, fontes, sensores e proteção.
4. **Corte:** spindle, inversor, fresas, fixação e aspiração.

## O que conferir

| Peça | Verificar |
|---|---|
| Trilhos de 20 mm | Trilhos e patins do mesmo fabricante; para emendar, peça extremidades preparadas |
| Cremalheira | Módulo 1,5, dentes retos ou helicoidais iguais aos do pinhão |
| Pinhão | Módulo 1,5, 20 dentes, furo igual ao eixo do redutor |
| Redutor | 5:1, baixa folga, entrada igual à flange e ao eixo do motor |
| Aço | Barras costumam ter 6 m; a máquina tem 6,10 m |
| Fuso 1605 | 5 mm por volta, pontas usinadas para os mancais |
| Motores e drivers | Kit do mesmo fabricante, com cabos de encoder para o comprimento real |
| Motor do Z | Com freio que trava sem energia |
| Placa Mesa 7i96S | Modelo exato; a 7i96 antiga é diferente |
| Computador | Compatível com LinuxCNC, porta Ethernet dedicada, aprovado no teste de latência |
| Spindle e inversor | Mesma faixa de potência; entrada igual à sua rede |
| Spindle a ar | Pinça ER20, para usar fresas de 3 e 6 mm |

## Cuidado com as quantidades

As cremalheiras somam cerca de 14 m: 6 m em cada lado do Y e 2 m no X. Compre peças que possam ser emendadas, do mesmo fabricante.

Não compre guias, motores nem aço antes de fechar o CAD: são os itens mais caros de errar.

## A fonte dos motores

Com drivers que aceitem 48 VCC:

```
corrente estimada = 4 motores × corrente por fase × 0,67
4 × 5 A × 0,67 ≈ 13,4 A
```

O ponto de partida é uma fonte de **48 VCC e 15 A**. Os 5 A são um exemplo: siga o manual do kit escolhido.

Use também uma fonte de **24 VCC** para sensores e freio e uma de **5 VCC** para a placa Mesa. Não ligue 24 V ou 48 V na alimentação de 5 V da placa.

## Ferramentas

- Básicas: chaves Allen, de fenda e de boca, ferro de solda, multímetro, trena, régua, esquadro e nível
- Para alinhar e montar: paquímetro, relógio comparador, furadeira, machos e alicate de crimpar

## Só avance quando

- [ ] Todos os itens tiverem especificação
- [ ] Motor, driver e fonte forem compatíveis
- [ ] O orçamento incluir frete, fresas, proteção e reserva

---

[← Etapa 2: Projeto e decisões](02-projeto.md) · [Início](../README.md) · [Etapa 4: Estrutura mecânica →](04-estrutura.md)

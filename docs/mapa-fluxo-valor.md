# Mapa de fluxo de valor

Como uma peça de ACM vai do pedido do cliente até a entrega, com esta máquina. O mapa mostra onde o trabalho **agrega valor** e onde ele **espera**.

![Mapa de fluxo de valor: cliente, pedido, desenho, programa, preparar chapa, corte e vinco, retirar e limpar, dobra, acabamento e entrega](../imagens/mapa-fluxo-valor.svg)

> Os campos com `___` ficam em branco até a máquina funcionar. Os números de operadores são estimativas. **Meça; não estime.**

## As etapas

| Etapa | O que acontece | Agrega valor? |
|---|---|---|
| Desenho | Arte do cliente vira desenho no Aspire 12 | Sim |
| Programa | Caminhos da fresa e G-code no pendrive | Sim |
| Preparar chapa | Buscar, carregar 1,5 × 5 m na mesa, fixar e zerar | Não, mas é necessária |
| **Corte e vinco** | A CNC corta e abre os vincos de dobra | **Sim** |
| Retirar e limpar | Separar peças e retalhos, aspirar cavaco | Não, mas é necessária |
| Dobra | Dobrar nos vincos | Sim |
| Acabamento | Montar, colar, fixar | Sim |

## Como preencher

| Campo | Como medir |
|---|---|
| TC, tempo de ciclo | Cronômetro do início ao fim da etapa, para uma chapa |
| TS, tempo de preparação | Tempo de trocar de serviço: fresa, zero, programa |
| Peças por chapa | Conte no programa do Aspire |
| Refugo | Peças perdidas ÷ peças cortadas |
| E, estoque ou fila | Quantas chapas ou peças esperam antes da etapa |
| Lead time | Do pedido à entrega, em dias |

Meça **5 serviços** e use a média. Depois, anote os números no [diário](../diario/README.md).

## Onde olhar primeiro

1. **Preparar chapa:** carregar 7,5 m² de ACM sozinho é lento e arriscado. Dois operadores e um carrinho ajudam.
2. **Filas antes da CNC:** a máquina parada esperando desenho custa mais que o desenho esperando a máquina.
3. **Refugo no vinco:** sobram só 0,8 mm de material; perda de passos no Z vira refugo. Veja o [eixo Z](../maquina/eixo-z.md).

---

[← Início](../README.md) · [Etapa 10: Do desenho ao primeiro corte](10-primeiro-corte.md)

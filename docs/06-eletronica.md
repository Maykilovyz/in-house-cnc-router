# Etapa 6: Elétrica e ligações

**Objetivo:** montar o painel e testar cada bloco antes de ligar o conjunto.

> ⚠️ Esta etapa envolve tensão de rede. O diagrama mostra blocos, **não** é um esquema elétrico para execução. Veja a [etapa 1](01-seguranca.md).

## Visão geral

```mermaid
flowchart LR
    R["Rede"] --> P["Proteção e<br/>chave geral"]
    P --> K["Circuito<br/>de segurança"]
    E["Emergência<br/>e rearme"] --> K
    K --> F["Fonte dos<br/>drivers"]
    P --> F2["2 fontes<br/>24 VCC"]
    P --> V["Inversor"]
    E --> V
    V --> SP["Spindle Tecmaf<br/>3 CV"]
    F --> D["4 drivers<br/>digitais"]
    D --> M["4 motores<br/>com encoder"]
    F2 --> A["DDCS V3.1"]
    A -->|"passo e direção"| D
    S["Sensores<br/>NPN"] --> A
    D -.->|"alarme"| K
    A -.->|"liga e velocidade"| V
```

A forma segura de parar o inversor depende do modelo: siga o manual.

A lista do quadro está na [parte 2](../maquina/2-eletrica.md) e a função de cada entrada, na [parte 3](../maquina/3-mecatronica.md).

## Alimentação da DDCS

1. Ligue uma fonte de 24 VCC em `24V` e `GND`.
2. Ligue **outra** fonte de 24 VCC em `COM+` e `COM-`.
3. Não una as duas nem use a fonte dos drivers.

Sem a segunda fonte, as entradas e saídas não funcionam.

## Ligação dos drivers

| Saída da DDCS | Ligar em |
|---|---|
| `XP+`, `XP-`, `XD+`, `XD-` | Passo e direção do driver X |
| `YP+`, `YP-`, `YD+`, `YD-` | Passo e direção dos **dois** drivers do Y |
| `ZP+`, `ZP-`, `ZD+`, `ZD-` | Passo e direção do driver Z |
| Saídas do eixo A | Livres |

1. Confirme que a entrada dos drivers aceita **5 V**.
2. Use pares trançados e blindados.
3. Ajuste 1600 pulsos por volta em todos, como ponto de partida.
4. Antes de ligar os dois drivers do Y juntos, confirme a corrente da saída ou use um distribuidor de sinal.
5. Leve os alarmes ao circuito de parada. **Se um lado do Y parar, o outro precisa parar também.**
6. Ligue o freio do Z por relé, de modo que ele trave sem energia.

> Nunca conecte ou desconecte um motor com o driver energizado.

## Spindle e inversor

- O circuito do spindle de 3 CV (cerca de 2,2 kW) deve ser dimensionado por profissional, com a corrente de entrada do manual do inversor.
- Nunca instale chave entre o inversor e o spindle para ligar e desligar em funcionamento.
- Use cabo blindado e aterre conforme o manual.
- Comece comandando pelo painel do inversor. Integre à DDCS depois.

## Sensores

1. Confirme na etiqueta: **NPN, 24 VCC e, de preferência, NF**.
2. Ligue marrom em `COM+`, azul em `COM-` e preto na entrada. Confira as cores no sensor.
3. Use os indutivos em limites e referência, com alvo de aço.
4. Respeite a distância de detecção do fabricante.
5. Deixe espaço entre o ponto de acionamento e o batente, para a máquina conseguir parar.
6. Afaste os cabos de sinal e de encoder dos cabos do spindle.

## Cabos longos

- Entre painel e spindle, o cabo pode passar de 10 m. Confira no manual do inversor o comprimento máximo e a necessidade de filtro.
- Calcule a bitola dos motores pela corrente e pelo comprimento.
- Use cabos flexíveis próprios para esteira.
- Ligue as emergências das duas pontas ao circuito de segurança, conforme o projeto.

## Ordem de testes

1. **Fora da tomada:** continuidade do terra, polaridade e ausência de curto.
2. **Fontes:** meça cada uma sem cargas.
3. **DDCS:** liga e mostra as entradas corretamente.
4. **Um driver e um motor:** pinhão desengatado, devagar.
5. **Demais motores:** um de cada vez.
6. **Sensores:** acione cada um com a mão.
7. **Emergência:** deve cortar a energia e não religar ao soltar.
8. **Spindle:** por último, sem fresa.

## Só avance quando

- [ ] A parte de rede estiver feita ou revisada por profissional
- [ ] Todos os botões de emergência funcionarem
- [ ] Todos os fios estiverem identificados
- [ ] O esquema real estiver em [`hardware/eletrica`](../hardware/eletrica/README.md)

---

[← Etapa 5: Sistema de movimento](05-movimento.md) · [Início](../README.md) · [Etapa 7: Controle com DDCS V3.1 →](07-controle.md)

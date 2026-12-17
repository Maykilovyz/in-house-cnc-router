# Etapa 6: Eletrônica

**Objetivo:** montar o painel e testar cada bloco antes de ligar o conjunto.

> ⚠️ Esta etapa envolve tensão de rede. O diagrama mostra blocos, **não** é um esquema elétrico para execução. Veja a [etapa 1](01-seguranca.md).

## Visão geral

```mermaid
flowchart LR
    R["Rede"] --> P["Proteção e<br/>chave geral"]
    P --> K["Contatora<br/>de segurança"]
    E["Emergência<br/>e rearme"] --> K
    K --> F["Fonte 48 V<br/>motores"]
    P --> F2["Fontes<br/>24 V e 5 V"]
    P --> V["Inversor"]
    E --> V
    V --> SP["Spindle 2,2 kW"]
    F --> D["4 drivers<br/>malha fechada"]
    D --> M["4 motores<br/>com encoder"]
    PC["PC com LinuxCNC"] -->|Ethernet| A["Mesa 7i96S"]
    F2 --> A
    A -->|"passo e direção"| D
    S["Fins de curso"] --> A
    D -.->|"alarme"| A
    A -.->|"liga e velocidade"| V
```

A forma segura de parar o inversor depende do modelo: siga o manual.

## Divisão das saídas

| Saída da placa | Joint | Motor |
|---|---|---|
| STEP0 / DIR0 | 0 | X |
| STEP1 / DIR1 | 1 | Y esquerdo |
| STEP2 / DIR2 | 2 | Y direito |
| STEP3 / DIR3 | 3 | Z |
| STEP4 / DIR4 | | Livre para expansão |

## Divisão das entradas

| Quantidade | Uso |
|---|---|
| 4 | Referência de X, Y esquerdo, Y direito e Z |
| 4 | Limites opostos |
| 1 | Alarme dos drivers |
| 1 | Estado da parada de emergência |
| 1 | Sonda de Z, no futuro |

São as 11 entradas da placa. Estude quais limites podem ser agrupados se precisar de mais.

## Ligação de cada driver

1. Ligue passo e direção em modo diferencial, com os pares trançados. A placa fornece sinais de 5 V.
2. Confirme que a entrada do driver aceita 5 V.
3. Ligue motor e encoder com os cabos e a pinagem do kit.
4. Ajuste 1600 pulsos por volta.
5. Leve o alarme dos drivers a uma entrada da placa. **Sem isso, um lado do Y pode parar e o outro continuar.**
6. Ligue o freio do Z de modo que ele trave ao faltar energia ou na emergência. Use relé e proteção conforme o manual.

> Nunca conecte ou desconecte um motor com o driver energizado.

## Spindle e inversor

- O circuito do spindle de 2,2 kW deve ser dimensionado por profissional, com a corrente de entrada do manual do inversor.
- Nunca instale chave entre o inversor e o spindle para ligar e desligar em funcionamento.
- Use cabo blindado e aterre conforme o manual.
- Comece comandando pelo painel do inversor. Integre ao LinuxCNC depois.

## Fins de curso

- Use contatos normalmente fechados (NF): um fio rompido também aciona a parada.
- Confira a tensão das entradas da placa antes de ligar sensores.
- As entradas isoladas da 7i96S aceitam de 4 a 36 VCC; use 24 V nos sensores.
- Afaste os cabos de sinal e de encoder dos cabos do spindle.
- Ligue o computador direto à placa por um cabo Ethernet, em porta dedicada.

## Cabos longos

- Entre painel e spindle, o cabo pode passar de 10 m. Confira no manual do inversor o comprimento máximo e a necessidade de filtro.
- Calcule a bitola dos motores pela corrente e pelo comprimento.
- Use cabos flexíveis próprios para esteira.
- Ligue as emergências das duas pontas em série no circuito de segurança.

## Ordem de testes

1. **Fora da tomada:** continuidade do terra, polaridade e ausência de curto.
2. **Fontes:** meça 48 V, 24 V e 5 V, sem cargas.
3. **Placa Mesa:** responde ao computador pela rede.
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

[← Etapa 5: Sistema de movimento](05-movimento.md) · [Início](../README.md) · [Etapa 7: Controle com LinuxCNC →](07-controle.md)

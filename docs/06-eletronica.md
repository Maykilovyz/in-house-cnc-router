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
    D --> M["4 motores"]
    F2 --> A["DDCS V3.1"]
    A -->|"passo e direção"| D
    S["6 sensores<br/>NPN NF"] --> A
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

1. Coloque a chave da fonte em **220 V** antes de energizar. Os HSS86 do X e do Y aceitam os 48 VCC dela. O STR8 do Z aceita até 75 VCC e usa a mesma fonte, com fusível de 6,25 A.
2. Os sinais do driver aceitam de 5 a 24 V: ligue direto nos 5 V da DDCS.
3. Use pares trançados e blindados.
4. Ajuste as chaves dos drivers pela [tabela da parte 3](../maquina/3-mecatronica.md#chaves-do-driver): X e Y com `SW1` em off e 8000 pulsos; Z no [STR8](../maquina/eixo-z.md#3-chaves-do-str8), com o seletor em `6` e 2000 pulsos.
5. Antes de ligar os dois drivers do Y juntos, confirme a corrente da saída ou use um distribuidor de sinal.
6. Leve os alarmes ao circuito de parada. **Se um lado do Y parar, o outro precisa parar também.**
7. Ligue o freio do Z conforme a seção abaixo.

> Nunca conecte ou desconecte um motor com o driver energizado.

## Freio do Z

O freio **solta com 24 VCC e trava sem energia**. O esquema com os relés está em [Eixo Z pronto para montar](../maquina/eixo-z.md#4-ligar-o-freio). A lógica:

| Momento | O que precisa acontecer |
|---|---|
| Ligar | O driver energiza o motor **primeiro**; o freio solta depois, com cerca de 1 s de atraso |
| Emergência ou falta de energia | O freio trava na hora |
| Alarme do driver do Z | O freio trava na hora |

- Alimente o freio pela fonte de 24 V, por contato de relé, nunca pela saída da DDCS.
- Coloque supressor (diodo ou varistor) na bobina e some a corrente dela à da fonte.
- **Teste com o Z apoiado em um calço:** desligue a energia e confira se ele não desce.

## Spindle e inversor

- ⚠️ O inversor entrega 7,3 A e o spindle pede 7,9 A. Limite e meça a corrente: [parte 2](../maquina/2-eletrica.md).
- O circuito deve ser dimensionado por profissional. Ligue o inversor em 220 V trifásico, em que ele puxa 8,9 A.
- Energize o inversor no máximo 10 vezes por hora.
- Nunca instale chave entre o inversor e o spindle para ligar e desligar em funcionamento.
- Use cabo blindado e aterre conforme o manual.
- Comece comandando pelo painel do inversor. Integre à DDCS depois.

## Sensores

1. Use os sensores novos, **NPN NF**. Os PNP antigos não ligam direto na DDCS.
2. Ligue marrom em `COM+`, azul em `COM-` e preto na entrada. Confira as cores na etiqueta.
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
2. **Fontes:** confira a chave 110/220 V e meça cada uma sem cargas. A dos drivers deve dar entre 45,6 e 50,4 V.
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

# Parte 2: Elétrica

Tudo o que recebe a energia da rede e a distribui: quadro, inversor e spindle.

> ⚠️ Projeto, montagem e testes do quadro devem ser feitos por profissional habilitado e autorizado, conforme a NR-10. Esta página lista funções, **não** é um esquema para execução.

## Componentes

### Quadro elétrico

| Item | Função | Situação |
|---|---|---|
| Caixa metálica com porta e ventilação filtrada | Proteger contra contato e cavaco | 🔎 |
| Chave geral com bloqueio por cadeado | Isolar a máquina para manutenção | ➕ |
| Disjuntores por circuito | Proteger contra sobrecorrente | 🔎 |
| DR | Proteger contra fuga à terra; tipo compatível com inversor | ➕ |
| DPS | Proteger contra surtos | ➕ |
| Contatoras de segurança | Retirar a energia de movimento na emergência | ➕ |
| Relé de segurança | Monitorar emergência e proteções | ➕ |
| Fonte dos drivers | Tensão conforme o manual do driver | 🔎 |
| Duas fontes de 24 VCC | Uma para a DDCS e outra para entradas e saídas | 🔎 |
| Barra de terra, bornes e identificação | Aterrar e organizar | 🔎 |

### Inversor de frequência

| Dado | Valor | Situação |
|---|---|---|
| Marca e modelo | | 🔎 |
| Potência | Compatível com 2,2 kW | 🔎 |
| Entrada | 220 V monofásico ou trifásico? | 🔎 |
| Saída | Trifásica, na tensão do spindle | 🔎 |
| Frequência máxima | Igual à nominal do spindle | 🔎 |
| Entrada de velocidade | 0 a 10 V, vinda da DDCS | 🔎 |

### Spindle Tecmaf de 3 CV

| Dado | Valor | Situação |
|---|---|---|
| Marca e potência | Tecmaf, 3 CV (cerca de 2,2 kW) | ✅ |
| Pinça e rotação | Há modelos anunciados com ER20 e 24.000 rpm | 🔎 confirmar na plaqueta |
| Refrigeração | Ar ou líquida: existem as duas versões | 🔎 |
| Tensão, corrente e frequência | Copiar da plaqueta | 🔎 |
| Protetor térmico | Ligar ao circuito de parada | 🔎 |

## Antes do primeiro giro

O [manual da Tecmaf](https://componentes.tecmaf.com.br/wp-content/uploads/2017/11/Manual-Motores-Folheto.pdf) pede para **parametrizar o inversor antes de instalar o motor**. Copie da plaqueta:

1. tensão máxima = tensão nominal;
2. frequência em que a tensão máxima é atingida = frequência nominal;
3. frequência máxima = frequência nominal;
4. corrente máxima = corrente nominal.

Confira também o aterramento entre spindle, inversor e máquina, a ligação do protetor térmico e o sentido de rotação, sem fresa.

> Parâmetros errados no inversor podem queimar o spindle.

## Pré-aquecimento diário

Sem carga, no primeiro uso do dia e sempre que o spindle esfriar:

| Rotação | Tempo |
|---|---|
| 50% da nominal | 2 minutos |
| 75% da nominal | 2 minutos |
| 100% da nominal | 1 minuto |

## Ligação com a controladora

| DDCS V3.1 | Inversor | Função |
|---|---|---|
| `M3` | Entrada de partida | Liga e desliga |
| `VSO` | Entrada analógica de 0 a 10 V | Velocidade |
| `COM-` | Comum dos sinais | Referência |

- A saída `M3` apenas fecha para o `COM-` e suporta no máximo **50 mA**.
- **Nunca ligue o `VSO` ao terra ou ao `COM-`:** isso pode danificar a controladora.
- Confirme no manual do inversor se a entrada aceita acionamento pelo negativo.
- Use cabo blindado, afastado dos cabos de potência.

## Regras do quadro

- Nada de chave ou contatora entre inversor e spindle para operação normal.
- Cabo do spindle blindado e aterrado conforme o manual do inversor.
- Potência de um lado, comando do outro; cruzamentos a 90°.
- A chave geral **não** é botão de liga e desliga (NR-12, 12.3.8).

## Dados para confirmar

- [ ] Foto da plaqueta do spindle
- [ ] Foto da etiqueta do inversor
- [ ] Rede do local: tensão e número de fases
- [ ] Lista do que já está no quadro

## Como montar

[Etapa 6: Elétrica e ligações](../docs/06-eletronica.md) · [Etapa 9: Spindle e fresas](../docs/09-spindle-e-fresas.md) · [Esquemas](../hardware/eletrica/README.md)

---

[← Parte 1: Mecânica](1-mecanica.md) · [As quatro partes](README.md) · [Parte 3: Mecatrônica →](3-mecatronica.md)

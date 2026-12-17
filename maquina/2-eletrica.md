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
| Contatoras de segurança | Retirar a energia de movimento na emergência; dimensionar para inversor e drivers | ➕ |
| [Painel Safety Box](4-nr12.md#painel-de-segurança-safety-box) com relé de segurança | Monitorar emergência e proteções; só até 2 CV em 220 V | ✅ modelo · ⚠️ |
| [Fonte dos drivers](https://loja.tecmaf.com.br/motores-de-passo-e-componentes-cnc/fontes-chaveadas/fonte-chaveada-1200w-48v-25-amp) | 48 VCC, 25 A | ✅ compatível com o driver |
| Duas fontes de 24 VCC | Uma para a DDCS e outra para entradas e saídas | 🔎 |
| Barra de terra, bornes e identificação | Aterrar e organizar | 🔎 |

### Fonte dos drivers

Tecmaf TMA-FC-1200W-48V-25A

| Dado | Valor |
|---|---|
| Saída | 48 VCC ± 5%, 25 A, 1200 W |
| Entrada | 110 ou 220 VCA, **escolhida por chave** |
| Consumo na rede em 220 V | Cerca de 4 A no uso estimado; mais de 6,4 A em carga total |
| Refrigeração | Ventoinha; até 50 °C |
| Medidas | 245 × 125 × 65 mm |

A rede do local é **220 V trifásica**.

**Corrente:** três motores de 6 A e o do Z, com até 3 A, pedem cerca de 14 A. A fonte de 25 A serve, com folga.

**Tensão:** o driver aceita de 30 a 110 VCC, então 48 V atendem. O driver do Z, um STR8, aceita de 24 a 75 VCC e também serve: [ajustes](3-mecatronica.md#driver-do-z).

> ⚠️ **Antes de energizar, com a fonte fora da tomada, coloque a chave em 220 V**. Ligada em 220 V com a chave em 110 V, a fonte queima.

- Use esta fonte **só para os drivers**. DDCS, sensores, relés e freio precisam de 24 V, de outras fontes.
- Leve um par de fios separado da fonte a cada driver, com proteção individual. Não faça a ligação de um driver para o outro.
- Deixe espaço livre para a ventoinha e proteja contra cavaco de alumínio.
- Os capacitores mantêm a saída energizada por um tempo depois do desligamento. O projeto de segurança precisa considerar isso ao definir onde a contatora corta.

### Inversor de frequência

[WEG CFW500B07P3B2DB20G2](https://www.mercadolivre.com.br/weg-cfw500b07p3b2db20g2-inversor-de-frequencia-1-unidad-branco/p/MLB27523995). Os dados abaixo são do catálogo WEG para o CFW500B07P3B2DB20; compare com a etiqueta do seu.

| Dado | Valor | Situação |
|---|---|---|
| Entrada | 200 a 240 V, monofásica ou trifásica | ✅ |
| Corrente de entrada | 18,2 A em monofásico; 8,9 A em trifásico | ✅ |
| Saída | **7,3 A**; motor de referência de 1,5 kW (2 CV) | ✅ ⚠️ |
| Sobrecarga | 10 A por 60 s | ✅ |
| Frequência | 0 a 500 Hz; o spindle usa 300 Hz | ✅ |
| Comando | 4 entradas digitais, NPN de fábrica, e 1 entrada de 0 a 10 V | ✅ |
| Parada segura (STO) | **Não disponível** nessa ficha | ✅ ⚠️ |
| Energização | No máximo 10 por hora, uma a cada 6 minutos | ✅ |

### Spindle Tecmaf de 3 CV

[Tecmaf TVS-47-2.2-20](https://loja.tecmaf.com.br/spindles-inversores/motor-spindle/motor-spindle-3cv-18-000-rpm-er-20)

| Dado | Valor | Situação |
|---|---|---|
| Potência | 2,2 kW (3 CV), serviço contínuo | ✅ |
| Rotação e frequência | **18.000 rpm a 300 Hz**, 2 polos | ✅ |
| Tensão e corrente | 220 V / **7,9 A** ou 380 V / 4,8 A | ✅ |
| Pinça | ER20, haste até 13 mm; acompanha pinças de 3, 4 e 6 mm | ✅ |
| Refrigeração | Ar, por ventoinha forçada | ✅ · 🔎 tensão da ventoinha |
| Protetor térmico | 130 °C; ligar ao circuito de parada | ✅ |
| Proteção e peso | IP50, 6,5 kg | ✅ |

### ⚠️ Inversor menor que o spindle

| | Spindle em 220 V | Inversor |
|---|---|---|
| Corrente | 7,9 A | 7,3 A |
| Potência | 2,2 kW | 1,5 kW |

O inversor entrega cerca de **92%** da corrente nominal do spindle. A regra é a corrente do inversor ser **igual ou maior** que a do motor.

**Decisão:** manter este inversor, que já foi testado e funcionou. A condição é não passar da corrente dele:

1. Limite `P0135` a **7,3 A**.
2. No primeiro corte de ACM, leia a corrente do motor em `P0003`. Girar sem carga não mostra o problema: é no corte que a corrente sobe.
3. Se passar de 7,3 A ou entrar em alarme, reduza o avanço ou a profundidade.
4. Se isso acontecer sempre, troque pelo modelo de 10 A (CFW500…B10P0, 2,2 kW).

| Corte | Corrente em `P0003` |
|---|---|
| Sem carga, 18.000 rpm | |
| ACM, passe de 1 mm | |
| Vinco em V | |

Ligue a entrada em **220 V trifásico**: o inversor puxa 8,9 A, em vez de 18,2 A em monofásico.

## Antes do primeiro giro

O [manual da Tecmaf](https://componentes.tecmaf.com.br/wp-content/uploads/2017/11/Manual-Motores-Folheto.pdf) pede para **parametrizar o inversor antes de instalar o motor**. Confira os valores na plaqueta e os parâmetros no [manual de programação do CFW500](https://cdn.automationdirect.com/static/manuals/wegdrives/cfw500_programming.pdf) da versão do seu inversor:

| Parâmetro | Função | De fábrica | Para este spindle |
|---|---|---|---|
| `P0202` | Tipo de controle | 0 (V/f) | 0 |
| `P0400` | Tensão do motor | Conforme o modelo | 220 V |
| `P0401` | Corrente do motor | Conforme o modelo | 7,9 A; consulte a WEG, pois passa dos 7,3 A |
| `P0402` | Rotação do motor | 1710 rpm | A da plaqueta (18.000 rpm) |
| `P0403` | Frequência do motor | 60 Hz | **300 Hz** |
| `P0145` | Frequência em que a tensão chega ao máximo | 60 Hz | **300 Hz** |
| `P0146` e `P0147` | Pontos intermediários da curva | 40 e 20 Hz | 200 e 100 Hz, na mesma proporção |
| `P0134` | Frequência máxima | 66 Hz | **300 Hz** |
| `P0135` | Corrente máxima de saída | Conforme o modelo | 7,3 A, o limite do inversor |
| `P0271` | Sinal das entradas | 0 (NPN) | 0, para o `M3` da DDCS |
| `P0222` e `P0227` | Velocidade e partida em modo remoto | 1 e 1 | 1 (`AI1`) e 1 (entrada digital) |

> **Não deixe `P0145` em 60 Hz.** O spindle de 300 Hz receberia a tensão máxima cinco vezes antes do ponto certo e poderia queimar.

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
| `M3` | `DI1` | Liga e desliga |
| `VSO` | `AI1`, de 0 a 10 V | Velocidade: 10 V = 18.000 rpm |
| `COM-` | `GND` dos sinais | Referência |

- A saída `M3` apenas fecha para o `COM-` e suporta no máximo **50 mA**.
- **Nunca ligue o `VSO` ao terra ou ao `COM-`:** isso pode danificar a controladora.
- As entradas do CFW500 vêm de fábrica em NPN, acionadas em 0 V. Combinam com o `M3` e consomem cerca de 4,5 mA, dentro do limite.
- Confira a posição dos bornes na etiqueta do inversor.
- Use cabo blindado, afastado dos cabos de potência.

## Regras do quadro

- Nada de chave ou contatora entre inversor e spindle para operação normal.
- **Não ligue e desligue o spindle cortando a entrada do inversor:** são no máximo 10 energizações por hora. Use o `M3`.
- Sem STO, a parada de emergência do spindle precisa ser definida no projeto de segurança, considerando o tempo até a fresa parar.
- A ventoinha do spindle precisa girar sempre que ele estiver ligado. Não a ligue na saída do inversor.
- Cabo do spindle blindado e aterrado conforme o manual do inversor.
- Potência de um lado, comando do outro; cruzamentos a 90°.
- A chave geral **não** é botão de liga e desliga (NR-12, 12.3.8).

## Dados para confirmar

- [x] Driver aceita 48 V
- [ ] Foto da plaqueta do spindle e tensão da ventoinha
- [ ] Foto da etiqueta do inversor
- [x] Decisão: manter o inversor
- [ ] Corrente do spindle medida em corte
- [x] Rede: 220 V trifásica
- [ ] Lista do quadro: corrente dos disjuntores e contatoras e modelo do relé de segurança

## Como montar

[Etapa 6: Elétrica e ligações](../docs/06-eletronica.md) · [Etapa 9: Spindle e fresas](../docs/09-spindle-e-fresas.md) · [Esquemas](../hardware/eletrica/README.md)

---

[← Parte 1: Mecânica](1-mecanica.md) · [As quatro partes](README.md) · [Parte 3: Mecatrônica →](3-mecatronica.md)

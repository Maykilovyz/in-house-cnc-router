# Parte 3: Mecatrônica

Tudo o que transforma o programa em movimento controlado.

```mermaid
flowchart LR
    U["Pendrive<br/>G-code"] --> D["DDCS V3.1"]
    D -->|"passo e direção"| DR["Drivers digitais"]
    DR --> M["Motores<br/>de passo"]
    M -->|encoder| DR
    S["Sensores"] --> D
    D -->|"M3 e 0 a 10 V"| I["Inversor"]
    DR -->|alarme| R["Circuito de parada"]
```

## Componentes

### Motores de passo

| Eixo | Quantidade | Situação |
|---|---|---|
| X | 1 de **12 N·m** | ✅ |
| Y | 2 de **12 N·m**, um de cada lado | ✅ |
| Z | 1 NEMA 23 de **2,0 N·m**, sem encoder, com redutor planetário 10:1 | ✅ · 🔎 corrente na etiqueta · ⚠️ sem freio definido |

| Dado | X e Y: [TMA-ES-34120](https://loja.tecmaf.com.br/motores-de-passo-e-componentes-cnc/easy-servo-com-encoder/motor-de-passo-com-encoder-12-0-nm-easy-servo-driver-21) | Z: [NEMA 23 de 4 fios](https://www.mercadolivre.com.br/motor-de-passo-nema-23-20kgfcm-4-fios/p/MLB2104029118) |
|---|---|---|
| Torque | **12 N·m, ou 120 kgf·cm** | **2,0 N·m, ou 20 kgf·cm** |
| Corrente | 6 A | Cerca de 3 A em um motor equivalente; 🔎 confirmar na etiqueta |
| Encoder | Sim | **Não** |
| Redutor | Nenhum | Planetário, **10:1** |

O motor 34080, de 8 N·m, fica de **reserva**. Não o use no Y: os dois lados precisam ser iguais.

> ⚠️ **O Z ainda pode descer sem energia.** Redutor planetário não é freio. [Veja a sugestão](../docs/02-projeto.md#5-eixo-z-fuso).

No X e no Y, o encoder permite ao driver perceber e corrigir atraso. Se o erro passar do limite, o driver entra em alarme. **No Z, sem encoder, uma perda de passos não é percebida.**

### Drivers digitais para motor com encoder

X e Y usam três **TMA.DES.HSS86**. Dados da etiqueta:

| Dado | Valor | Situação |
|---|---|---|
| Alimentação | 30 a 110 VCC ou 24 a 80 VCA | ✅ a fonte de 48 V serve |
| Sinais | 5 a 24 V | ✅ aceita os 5 V da DDCS |
| Saídas | `ALM` (alarme) e `PEND` (posição atingida) | ✅ |
| Luzes | Verde: ligado. Vermelha: alarme | ✅ |

#### Chaves do driver

Ajuste com o driver **desligado**:

| Chave | Função | X | Y esquerdo | Y direito |
|---|---|---|---|---|
| `SW1` | Motor: on = 8 N·m; off = 12 N·m | **off** | **off** | **off** |
| `SW2` | Sentido: off = anti-horário; on = horário | Testar | off | on |
| `SW3` | Pulsos por volta | on | on | on |
| `SW4` | Pulsos por volta | off | off | off |
| `SW5` | Pulsos por volta | on | on | on |
| `SW6` | Pulsos por volta | off | off | off |
| | **Resultado** | **4000** | **4000** | **4000** |

- O quarto HSS86 fica de reserva, já ajustado igual.
- Os dois lados do Y costumam precisar de `SW2` opostos, pois os motores ficam espelhados. Teste com os pinhões desengatados.

| Pulsos | SW3 | SW4 | SW5 | SW6 |
|---|---|---|---|---|
| 800 | off | on | on | on |
| 1600 | on | off | on | on |
| 3200 | off | off | on | on |
| 4000 | on | off | on | off |
| 5000 | off | off | on | off |
| 8000 | on | on | off | off |

#### Driver do Z

O driver é o **Applied Motion STR8** (5000-158). Ele **serve** para este motor:

| Item | STR8 | Situação |
|---|---|---|
| Alimentação | 24 a 75 VCC | ✅ a fonte de 48 V serve, com folga |
| Sinais | 5 a 24 V, diferencial | ✅ liga direto na DDCS |
| Corrente na posição `7` | 3,36 A de pico, para motor de 2,8 A | ✅ próxima de um motor de 3 A |
| Encoder | Não lê | ⚠️ não percebe perda de passos |

O seletor guarda ajustes de motores da própria marca. A posição `7` combina com o seu motor na **corrente**, mas não no torque nem na inércia, como o manual pede. Por isso, trate-a como ponto de partida e teste.

> ⚠️ **Antes de ligar, leia a corrente na etiqueta do motor.** Abaixo de 2,5 A por fase, não use a posição `7` sem refazer a conta. As posições `3` a `6`, `8`, `9` e `A` a `F` passam mais corrente que a `7`: não use.

Ajuste com o driver **desligado**:

| Chave | Posição | Resultado |
|---|---|---|
| `MOTOR` (seletor) | **7** | 3,36 A de pico no máximo |
| `SW1` e `SW2` | **on, on** | Corrente em 70%, cerca de 2,4 A de pico |
| `SW3` | **off** | Carga leve para o motor |
| `SW4` | **off** | 90% da corrente com o Z parado, indicado para carga vertical |
| `SW5`, `SW6`, `SW7` | **on, on, off** | **2000** pulsos por volta |
| `SW8` | **off** | Autoteste desligado |

Com o redutor de 10:1, isso dá **4000 passos por mm**. Se a DDCS não aceitar esse número, use 400 pulsos suaves (`SW5` off, `SW6` off, `SW7` on), que dão 800 passos por mm.

**Ligação**

| STR8 | Ligar em |
|---|---|
| `V+` e `V-` | Fonte de 48 V, com fusível de 6,25 A no `V+` |
| `A+`, `A-`, `B+`, `B-` | As duas bobinas do motor. Com o motor solto, os dois fios da mesma bobina dão continuidade |
| `STEP+`, `STEP-` | `ZP+`, `ZP-` da DDCS |
| `DIR+`, `DIR-` | `ZD+`, `ZD-` da DDCS |
| `EN+`, `EN-` | Deixe sem ligar: acionar esta entrada **desliga** o motor |
| `FAULT+`, `FAULT-` | Relé de interface do alarme: até 30 VCC e 80 mA, com diodo na bobina |

- A saída `FAULT` **fecha** quando há defeito. Um fio solto não é percebido, então teste esse alarme.
- Ela avisa tensão errada, excesso de corrente e bobina aberta, **não** perda de passos.
- Primeiro teste: motor **fora do fuso** e `SW8` em on. Ele deve girar duas voltas para cada lado. Depois, volte `SW8` para off.
- Se vibrar, perder passos ou passar de 80 °C na carcaça, pare e revise o ajuste.

Fonte: [manual do STR4 e STR8](https://assets.omega.com/manuals/MSTR4_8_SERIES.pdf) e etiqueta do driver.

**Outra opção:** [Tecmaf TMA-DMPE-542](https://loja.tecmaf.com.br/motores-de-passo-e-componentes-cnc/driver-motor-de-passo/driver-para-motor-de-passo-4-2), com corrente ajustável de 1 a 3 A. Ele aceita no máximo 50 V, e a fonte de 48 V pode chegar a 50,4 V: meça antes.

> ⚠️ **Não ligue o NEMA 23 no HSS86.** Esse driver é para motores NEMA 34 com encoder.

### Sensores de fim de curso

| Tipo | Detecta | Uso recomendado |
|---|---|---|
| Indutivo | Metal | **Limites e referência** de X, Y e Z |
| Capacitivo | Metal, plástico, pó, umidade | Detectar material; pode disparar em falso com cavaco |

**Decisão:** trocar os sensores PNP por **indutivos NPN, NF, 24 VCC**, com 4 mm (M12) ou 8 mm (M18) de detecção.

São **6 sensores, dois por eixo**:

| Eixo | Sensor de referência (*home*) | Sensor do outro extremo |
|---|---|---|
| X | `XHOME`, também como limite | Limite |
| Y | `YHOME`, também como limite | Limite |
| Z | `ZHOME`, em cima, também como limite | Limite de baixo |

- O *home* usa um sensor por eixo; o outro protege o fim do curso.
- Use os **indutivos** nessas posições. O capacitivo pode disparar com cavaco e pó.
- Os PNP atuais **não funcionam** ligados direto: a entrada da DDCS aciona ao ser levada ao `COM-`, e o PNP entrega +24 V.
- Coloque o sensor **ao lado** do alvo, para ele nunca bater.

Ligação de um sensor NPN:

| Fio do sensor | Cor mais comum | Ligar em |
|---|---|---|
| Positivo | Marrom | `COM+` |
| Negativo | Azul | `COM-` |
| Sinal | Preto | Entrada correspondente |

Confira as cores na etiqueta do sensor.

> Fim de curso comum protege a máquina, **não pessoas**. Ele não substitui os dispositivos exigidos pela [NR-12](4-nr12.md).

### Controladora DDCS V3.1

| Característica | Valor do manual |
|---|---|
| Eixos | **4** nesta unidade |
| Pulso e direção | Diferencial, 5 V, até 500 kHz por eixo |
| Entradas e saídas | 16 entradas e 3 saídas isoladas |
| Alimentação | Duas fontes de 24 VCC: `24V/GND` e `COM+/COM-` |
| Corrente das fontes | Pelo menos 1 A em cada uma |
| Spindle | 0 a 10 V |
| Arquivos | G-code por pendrive, sem computador |

Fonte: [manual da DDCS V3.1](https://download.robokits.co.in/downloads/rmcs_2410_DDCS_v3.1.pdf).

## Entradas

| Entrada | Uso | Ligação |
|---|---|---|
| `XHOME`, `YHOME`, `ZHOME` | Referência | Sensor indutivo |
| `XL++`, `XL--` | Limites do X | Sensor indutivo |
| `YL++`, `YL--` | Limites do Y | Sensor indutivo |
| `ZL++`, `ZL--` | Limites do Z | Sensor indutivo |
| `PROBE` | Sonda de ferramenta | Opcional |
| `ESTOP` e `COM` | Aviso de emergência à controladora | Contato auxiliar do circuito de segurança |

O manual permite usar um só sensor para referência e limite do mesmo lado. Nas descrições de `AL++` e `ZL--` há uma troca de texto no manual: siga o nome gravado na placa e teste uma por uma.

## Os dois motores do Y

O manual **não descreve** uma função para usar o eixo A como par sincronizado do Y. A forma proposta é ligar os **dois drivers do Y à mesma saída `Y`**:

1. Leve `YP+/YP-` e `YD+/YD-` aos dois drivers.
2. Confirme se a saída suporta duas entradas; senão, use um distribuidor de sinal.
3. Inverta o sentido de um dos lados **no próprio driver**, pela chave `SW2`.
4. Configure os dois drivers exatamente iguais.

Consequências:

- A controladora não alinha o pórtico sozinha. O esquadro vem dos **batentes mecânicos**, ajustados com a máquina desligada.
- A DDCS não sabe se só um lado parou. **O alarme de qualquer driver precisa parar os dois lados**, pelo circuito de parada.

Se o firmware da sua unidade tiver opção de eixo duplo, envie uma foto da tela de parâmetros antes de mudar esta ligação.

## Ligação do alarme

Reúna as saídas de alarme dos drivers, por relés de interface, em um circuito que derrube a energia de movimento. O manual da DDCS não indica entrada própria para isso. O projeto final cabe ao responsável pelo sistema de segurança.

## Dados para confirmar

- [x] Versão da DDCS: 4 eixos
- [x] Etiquetas do motor e do driver
- [x] Motores: 34120 no X e no Y; NEMA 23 de 2,0 N·m com redutor 10:1 no Z
- [x] Driver do Z: Applied Motion STR8
- [x] Decisão: trocar os sensores por NPN NF
- [ ] Modelo dos sensores novos
- [ ] Motor do Z: corrente na etiqueta e se tem eixo atrás
- [ ] Freio do Z
- [ ] Versão do firmware

## Como montar

[Etapa 6: Elétrica e ligações](../docs/06-eletronica.md) · [Etapa 7: Controle com DDCS V3.1](../docs/07-controle.md)

---

[← Parte 2: Elétrica](2-eletrica.md) · [As quatro partes](README.md) · [Parte 4: NR-12 →](4-nr12.md)

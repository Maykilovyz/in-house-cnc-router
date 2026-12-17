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

### Motores de passo com encoder

| Eixo | Quantidade | Situação |
|---|---|---|
| X | 1 | 🔎 modelo, torque e corrente |
| Y | 2, um de cada lado | 🔎 |
| Z | 1, com freio que trava sem energia | 🔎 tem freio? |

O encoder permite ao driver perceber e corrigir atraso. Se o erro passar do limite, o driver entra em alarme.

### Drivers digitais para motor com encoder

| Dado | Situação |
|---|---|
| Marca, modelo e quantidade (4 esperados) | 🔎 |
| Tensão de alimentação | 🔎 |
| Entrada de passo e direção compatível com 5 V | 🔎 |
| Saída de alarme | 🔎 |
| Pulsos por volta configurados | 🔎 |

### Sensores de fim de curso

| Tipo | Detecta | Uso recomendado |
|---|---|---|
| Indutivo | Metal | **Limites e referência** de X, Y e Z |
| Capacitivo | Metal, plástico, pó, umidade | Detectar material; pode disparar em falso com cavaco |

A entrada da DDCS V3.1 aciona quando é ligada ao `COM-`. Portanto:

- use sensor de 3 fios, **NPN**, para 24 VCC. **PNP não funciona ligado direto**;
- prefira **NF**: se o fio romper, a máquina entende como limite acionado;
- confirme que todos os sensores são do mesmo tipo.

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
| Eixos | 3 ou 4, conforme a versão |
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
3. Inverta o sentido de um dos lados **no próprio driver**, se necessário.
4. Configure os dois drivers exatamente iguais.

Consequências:

- A controladora não alinha o pórtico sozinha. O esquadro vem dos **batentes mecânicos**, ajustados com a máquina desligada.
- A DDCS não sabe se só um lado parou. **O alarme de qualquer driver precisa parar os dois lados**, pelo circuito de parada.

Se o firmware da sua unidade tiver opção de eixo duplo, envie uma foto da tela de parâmetros antes de mudar esta ligação.

## Ligação do alarme

Reúna as saídas de alarme dos drivers, por relés de interface, em um circuito que derrube a energia de movimento. O manual da DDCS não indica entrada própria para isso. O projeto final cabe ao responsável pelo sistema de segurança.

## Dados para confirmar

- [ ] Versão da DDCS: 3 ou 4 eixos
- [ ] Modelo dos motores e drivers
- [ ] Modelo dos sensores: NPN ou PNP, NA ou NF
- [ ] Se o motor do Z tem freio
- [ ] Versão do firmware

## Como montar

[Etapa 6: Elétrica e ligações](../docs/06-eletronica.md) · [Etapa 7: Controle com DDCS V3.1](../docs/07-controle.md)

---

[← Parte 2: Elétrica](2-eletrica.md) · [As quatro partes](README.md) · [Parte 4: NR-12 →](4-nr12.md)

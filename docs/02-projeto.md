# Etapa 2: Projeto e decisões

**Objetivo:** transformar as medidas da máquina em escolhas e cálculos.

## 1. Confirme o uso

| Pergunta | Resposta |
|---|---|
| Maior chapa | 1,5 × 5 m |
| Espessura do ACM | 5 mm |
| Trabalho | Corte e vinco para dobra |
| Erro aceitável | 0,2 mm |
| Espaço no local | 8 × 12 m; a máquina com circulação pede cerca de 4,2 × 8,1 m |
| Rede elétrica | 220 V trifásica |
| Quem vai operar | Funcionários: a NR-12 se aplica |
| Programa | Aspire 12 |

## 2. Medidas da máquina

| Medida externa | Valor |
|---|---|
| Frente (X) | 2,20 m |
| Comprimento (Y) | 6,10 m |
| Altura da mesa | 0,70 m |
| Altura total | 1,16 m no [desenho v01](../hardware/cad/base-e-portico.md), sem o motor do Z |
| Largura com os motores do Y | 2,34 m |

### Área útil estimada

| Eixo | Conta | Curso |
|---|---|---|
| X | 2200 − 300 (laterais) − 200 (carro) − 50 (folgas) | **1650 mm** |
| Y | 6100 − 400 (base do pórtico) − 100 (folgas) | **5600 mm** |

Com isso, uma chapa de **1500 × 5000 mm** deve caber inteira. Uma de 2000 mm de largura não caberia. Confira as chapas do seu fornecedor antes de fechar o CAD.

### Alturas

| Medida | Valor |
|---|---|
| Altura da mesa | **0,70 m** |
| Topo da placa do Z, no desenho | **1,16 m** |
| Vão livre sob a ponte, no desenho | **0,186 m** |

O pórtico ficou mais baixo que o 1,50 m previsto no começo, e isso é bom: quanto mais alta a travessa, mais o conjunto balança. O motor do Z ainda vai acima da placa, então a altura final será maior que 1,16 m. Para ACM, bastam cerca de 100 a 150 mm livres sob a travessa.

### Por que pórtico móvel

Uma mesa móvel de 6 m pediria cerca de 12 m de espaço. Com pórtico móvel, a chapa fica parada e só a ponte anda.

## 3. Estrutura

**Tubo:** metalon **galvanizado** 100 × 100 × **3 mm**, em barras de 6 m, para a base e o pórtico. A estrutura será **soldada**.

### 6,10 m sem emenda

**Decisão:** longarinas de 5,90 m, com um tubo de 2,20 m atravessado em cada ponta:

```
0,10 m (fechamento) + 5,90 m (longarina) + 0,10 m (fechamento) = 6,10 m
```

- Os fechamentos vão **na mesma altura** das longarinas. A guia e a cremalheira têm 6,00 m: centralizadas, passam 5 cm sobre o tubo de cada ponta.
- Esmerilhe a solda dessa junta e leve a barra chata por cima dela, para as guias não encontrarem degrau.

### Travessa do pórtico

Flexão aproximada com vão de 2 m, carga central de 400 N e peso próprio:

| Montagem | Flexão |
|---|---|
| 1 tubo de 100 × 100 × 3 mm | 0,23 mm |
| 2 tubos lado a lado | 0,14 mm |
| **2 tubos um sobre o outro, soldados (100 × 200 mm)** | **0,05 mm** |

**Use dois tubos, um sobre o outro.** Com um só, a travessa cede mais que os 0,2 mm de erro aceitável. A solda precisa unir os dois ao longo do comprimento, em trechos alternados. Cada guia do X fica em um tubo, com boa distância entre elas.

A conta supõe apoio simples e **não inclui torção**. Um engenheiro precisa validar.

### Base

Com metade de um pórtico de 120 kg entre pés a cada 1 m, a longarina cede no máximo **0,04 mm**. Com os 4 pés por lado do desenho v01, o vão é de quase 2 m e ela cede até **0,16 mm**: [coloque mais 3 por lado](../hardware/cad/base-e-portico.md#o-que-corrigir-antes-de-cortar). A barra chata sob as guias continua recomendada: 3 mm é pouco para rosca.

**Temperatura:** com variação de 10 °C, 6 m de aço mudam cerca de 0,7 mm. Uma chapa de alumínio de 5 m mudaria cerca de 1,1 mm. Em peças longas, isso supera o erro de 0,2 mm.

### Quantidade de metalon

O desenho v01 tem um quadro em cima e outro embaixo, com travessas internas nos dois. Com a ponte dupla e mais pés, já aprovados, são **9 barras de 6 m**. As 3 que faltavam **já foram compradas**.

As peças e o plano de corte estão em [Base e pórtico: desenho v01](../hardware/cad/base-e-portico.md#quantidade-de-metalon). **Não corte antes da versão v02.**

**Transporte:** soldada, a base vira uma peça só de 2,20 × 6,10 m. Confira portas e içamento antes de soldar.

## 4. Contas de X e Y: cremalheira

### Por que não correia GT2

Estimativa por lado do Y, com pórtico de 120 kg, aceleração de 500 mm/s², 30 N de atrito e 100 N de corte:

```
força total = 120 × 0,5 + 30 + 100 = 190 N
por lado    = 95 N
```

Uma GT2 de 6 mm de um fabricante é especificada para cerca de 28 N. Em proporção, 15 mm dariam perto de 70 N, abaixo do necessário. O reforço de aço muda esse valor, mas em 6 m a correia também estica mais e perde posição.

### Cremalheira helicoidal

Peças desta máquina: [cremalheira](https://loja.tecmaf.com.br/movimentacao-linear/cremalheira-helicoidal/cremalheira-helicoidal-furada-modulo-1-5-q8) módulo 1,5 e [pinhão](https://loja.tecmaf.com.br/movimentacao-linear/engrenagem-helicoidal/engrenagem-helicoidal-modulo-1-5-24-dentes) de 24 dentes. O ângulo de 19°31′42″ vem de outra versão do mesmo pinhão na loja: confirme na calibração.

```
avanço por volta do pinhão = π × 1,5 × 24 ÷ cos(19°31′42″) = 120 mm
passos/mm = pulsos por volta × redução ÷ 120
```

Os motores são ligados **direto ao pinhão, sem redutor**:

| Pulsos por volta | Passos por mm | Menor movimento |
|---|---|---|
| 1600 | 13,333 | 0,075 mm |
| 4000 | 33,333 | 0,03 mm |
| **8000 (usar este)** | **66,667** | **0,015 mm** |

> A DDCS só aceita **50 passos por mm ou mais**. Por isso, 1600 e 4000 pulsos não servem nesta máquina.

A 10.000 mm/min são 83 rpm e cerca de 11.000 pulsos/s com 8000 pulsos por volta. A DDCS chega a 500.000.

### Motores de X e Y

X e Y usam o motor [TMA-ES-34120, de 12 N·m](https://loja.tecmaf.com.br/motores-de-passo-e-componentes-cnc/easy-servo-com-encoder/motor-de-passo-com-encoder-12-0-nm-easy-servo-driver-21). Com metade do torque, 90% de eficiência e raio de 19,1 mm:

```
força por lado = 6 × 0,9 ÷ 0,0191 ≈ 283 N
dois lados     ≈ 565 N, contra 190 N estimados
```

A força atende, com cerca do triplo do necessário. **O limite pode ser o eixo do motor.** O pinhão helicoidal, montado direto nele, empurra nos dois sentidos:

| Situação | Para o lado (radial) | Ao longo do eixo (axial) |
|---|---|---|
| Uso normal, 95 N por lado | 102 N | 34 N |
| Pico, 283 N por lado | **303 N** | **100 N** |
| Limite de um [motor NEMA 34 parecido](https://kalatec.com.br/motor-de-passo-90kg-cm) | 220 N | 60 N |

No uso normal, atende; no pico, passa do limite. Comece com aceleração baixa e **apoie o pinhão em um mancal próprio**, se houver espaço. Confirme os limites do 34120 com a Tecmaf.

Refaça a conta com o peso real: só o spindle e os quatro motores somam cerca de **25 kg**.

**Velocidade com 48 V:** pela estimativa, o motor mantém metade do torque até cerca de 275 rpm, ou 33.000 mm/min. A fonte não limita X e Y.

### ⚠️ Dá para chegar a 0,2 mm?

| Fonte de erro | Valor aproximado |
|---|---|
| Resolução, com 8000 pulsos por volta | 0,015 mm |
| Motor cedendo com 50 N de corte por lado | 0,03 mm |
| Folga entre pinhão e cremalheira | Medir; depende do ajuste |
| Flexão da travessa dupla | 0,05 mm |
| Temperatura, chapa de 5 m e 10 °C | 1,1 mm |

**Em peças pequenas e médias, é possível, mas apertado.** Em 5 m de comprimento, não conte com isso, por causa da temperatura e do erro acumulado da cremalheira.

Monte e meça sem redutor. Se o erro passar de 0,2 mm, o primeiro reforço é um [redutor planetário 4:1](https://loja.tecmaf.com.br/motores-de-passo-e-componentes-cnc/redutor-planetario/redutor-planetario-nema-34-reducao-41-de-alta-precisao-825): ele divide por quatro o menor movimento e a parcela do motor. Deixe espaço na placa do motor para isso.

## 5. Eixo Z: fuso

**Decisão:** motor **NEMA 23 de 1,9 N·m com freio de fábrica** ([Kalatec HT23-401-BRAKE](https://www.kalatec.com.br/motor-de-passo-nema-23-com-freio/)), ligado **direto no fuso**, com o driver **STR8**.

```
passos/mm = pulsos por volta ÷ 5 = 2000 ÷ 5 = 400
```

| | **Direto no fuso** | Com redutor 10:1 |
|---|---|---|
| Passos por mm | **400** | 4000 |
| Velocidade com o motor a 600 rpm | **3.000 mm/min** | 300 mm/min |
| Força máxima no fuso, corrente em 80% | **1.700 N** | 17.000 N |
| Limite do fuso (carga dinâmica) | 7.600 N | 7.600 N |

- **O redutor saiu** porque deixava o Z lento e com força para danificar o fuso.
- **O freio é obrigatório:** fuso de esferas não segura o peso sozinho. Sem energia, o Z desce.
- **Não há encoder:** faça o *home* ao ligar e confira a profundidade do vinco a cada chapa. No vinco, sobram só 0,8 mm de material.

Peça desta máquina: [fuso de esferas 1605 de 300 mm](https://www.mercadolivre.com.br/fuso-esfera-1605-x-300mm---castanha--suporte--bkbf-12/up/MLBU3101159399), com curso estimado de 160 mm. A conta do curso está na [parte 1](../maquina/1-mecanica.md#curso-real-do-z).

**Peças, ligação, parâmetros e testes:** [Eixo Z pronto para montar](../maquina/eixo-z.md).

## 6. Componentes definidos

| Item | Escolha | Consequência no projeto |
|---|---|---|
| Transmissão X e Y | Cremalheira helicoidal módulo 1,5 e pinhão de 24 dentes | Esforço lateral no pinhão; conta própria de passo |
| Transmissão Z | Fuso de esferas 1605 de 300 mm | Freio no motor; curso estimado de 160 mm |
| Motores | X e Y: NEMA 34 de 12 N·m com encoder, sem redutor. Z: NEMA 23 de 1,9 N·m com freio, sem encoder e sem redutor | X e Y: HSS86. Z: STR8. Todos com saída de alarme |
| Controle | DDCS V3.1 | Trabalha sem computador; os dois motores do Y dividem a mesma saída |
| Spindle | Tecmaf 3 CV, 18.000 rpm, 300 Hz, 7,9 A em 220 V | Inversor mantido; medir a corrente em corte |
| Inversor | WEG CFW500 de 7,3 A | Mantido após teste; não passar de 7,3 A |
| Sensores | 6 indutivos NPN NF, a comprar no lugar dos PNP | Ligam direto na DDCS |

Detalhes em [as quatro partes](../maquina/README.md).

## 7. Regras de desenho

- Deixe o pórtico baixo. Para ACM, pouco curso de Z já atende.
- Use dois motores no Y, um de cada lado.
- Afaste os patins entre si para resistir à torção.
- Preveja ajuste da folga entre pinhão e cremalheira.
- Use pés niveladores a cada metro, aproximadamente.
- Divida a mesa em módulos substituíveis.
- Deixe furos oblongos ou calços para alinhar.
- Apoie a chapa inteira: chapa fina sem apoio vibra.
- Faça a mesa de sacrifício substituível.

## 8. Modele antes de montar

Monte em CAD (FreeCAD, SketchUp ou Fusion) com as medidas reais das peças. Confira colisões nos extremos e guarde os arquivos em [`hardware/cad`](../hardware/cad/README.md).

## Só avance quando

- [x] A tabela de uso estiver preenchida
- [x] A altura de 70 cm estiver esclarecida: é a da mesa
- [x] A montagem de 6,10 m sem emenda estiver definida
- [ ] A estrutura estiver validada por profissional
- [ ] Peso do pórtico e margem dos motores estiverem calculados
- [ ] O CAD mostrar os cursos sem colisão
- [ ] As decisões estiverem no [diário](../diario/README.md)

---

[← Etapa 1: Segurança](01-seguranca.md) · [Início](../README.md) · [Etapa 3: Lista de materiais →](03-materiais.md)

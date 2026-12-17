# Etapa 2: Projeto e decisões

**Objetivo:** transformar as medidas da máquina em escolhas e cálculos.

## 1. Confirme o uso

| Pergunta | Minha resposta |
|---|---|
| Qual o maior letreiro que vou cortar? | |
| Qual a espessura do ACM (3 mm, 4 mm)? | |
| Só cortar, ou também fazer vinco para dobra? | |
| Que erro é aceitável? | |
| Tenho cerca de 4,2 × 8,1 m livres? | |
| Qual o orçamento, com fresas e proteção? | |
| Minha rede é 127 V ou 220 V? | |

## 2. Medidas da máquina

| Medida externa | Valor |
|---|---|
| Frente (X) | 2,20 m |
| Comprimento (Y) | 6,10 m |
| Altura (Z) | 0,70 m |

### Área útil estimada

| Eixo | Conta | Curso |
|---|---|---|
| X | 2200 − 300 (laterais) − 200 (carro) − 50 (folgas) | **1650 mm** |
| Y | 6100 − 400 (base do pórtico) − 100 (folgas) | **5600 mm** |

Com isso, uma chapa de **1500 × 5000 mm** deve caber inteira. Uma de 2000 mm de largura não caberia. Confira as chapas do seu fornecedor antes de fechar o CAD.

### A altura de 70 cm

Falta definir se 70 cm é a altura **da mesa** ou **da máquina inteira**:

| Se 70 cm for | Consequência |
|---|---|
| A altura da mesa | Boa para trabalhar; o pórtico ultrapassa essa medida |
| A altura total | A mesa fica perto de 40 a 45 cm, baixa para carregar chapas |

- [ ] Altura definida: ____

### Por que pórtico móvel

Uma mesa móvel de 6 m pediria cerca de 12 m de espaço. Com pórtico móvel, a chapa fica parada e só a ponte anda.

## 3. Estrutura

**Emenda:** barras de aço costumam ter 6 m, e a máquina tem 6,10 m. Escolha entre:

1. Reduzir o comprimento para 6,00 m e evitar emendas nas longarinas.
2. Manter 6,10 m e emendar, com reforço e emendas desencontradas nos dois lados.

**Transporte:** confira portas, corredores e caminhão. A base pode ser feita em dois ou três módulos parafusados, com pinos-guia.

**Travessa do pórtico:** flexão aproximada com vão de 2 m, carga central de 400 N e peso próprio, em tubo quadrado de aço:

| Tubo | Flexão aproximada |
|---|---|
| 100 × 100 × 4 mm | 0,19 mm |
| 150 × 150 × 5 mm | 0,06 mm |

O tubo de 150 mm é o ponto de partida. A conta supõe apoio simples e **não inclui torção**, importante porque o spindle fica à frente da travessa. Peça a um engenheiro mecânico para validar a estrutura.

**Temperatura:** com variação de 10 °C, 6 m de aço mudam cerca de 0,7 mm. Uma chapa de alumínio de 5 m mudaria cerca de 1,1 mm. Em peças longas, isso pode superar o erro da máquina.

## 4. Contas de X e Y: cremalheira

### Por que não correia GT2

Estimativa por lado do Y, com pórtico de 120 kg, aceleração de 500 mm/s², 30 N de atrito e 100 N de corte:

```
força total = 120 × 0,5 + 30 + 100 = 190 N
por lado    = 95 N
```

Uma GT2 de 6 mm de um fabricante é especificada para cerca de 28 N. Em proporção, 15 mm dariam perto de 70 N, abaixo do necessário. O reforço de aço muda esse valor, mas em 6 m a correia também estica mais e perde posição.

### Cremalheira helicoidal

Você já tem a cremalheira, mas ainda faltam o módulo, o ângulo e os dentes. O exemplo abaixo usa **módulo normal 1,5, pinhão de 20 dentes, hélice de 19°31′42″ e redução 5:1**:

```
avanço do pinhão = π × 1,5 × 20 ÷ cos(19°31′42″) = 100 mm
avanço por volta do motor = 100 ÷ 5 = 20 mm
passos/mm = 1600 ÷ 20 = 80
resolução = 0,0125 mm
```

A 10.000 mm/min, o motor gira a 500 rpm e a controladora gera cerca de 13.300 pulsos/s. A DDCS chega a 500.000.

**Sem redutor**, no mesmo exemplo, seriam 16 passos/mm e 0,0625 mm por pulso, com um quinto da força. Por isso é importante confirmar se há redutor.

### Motores de X e Y

Exemplo com motor de 4 N·m, metade do torque em movimento e 90% de eficiência. O raio primitivo do pinhão é 15,9 mm:

```
força por lado = 2 × 5 × 0,9 ÷ 0,0159 ≈ 565 N
dois lados     ≈ 1.130 N, contra 190 N necessários
```

Refaça com o torque dos seus motores a 500 rpm e o peso real do pórtico. Confira também o limite do redutor e da cremalheira.

## 5. Eixo Z: fuso

```
passos/mm = pulsos por volta ÷ avanço do fuso por volta
fuso com 5 mm por volta: 1600 ÷ 5 = 320
```

Fuso de esferas **não segura o peso sozinho**: o motor do Z precisa de freio que trave sem energia. Fuso trapezoidal de avanço pequeno costuma segurar, mas tem mais folga. Teste o seu.

## 6. Componentes definidos

| Item | Escolha | Consequência no projeto |
|---|---|---|
| Transmissão X e Y | Cremalheira helicoidal | Esforço lateral no pinhão; conta própria de passo |
| Motores | De passo com encoder | Driver com saída de alarme |
| Controle | DDCS V3.1 | Trabalha sem computador; os dois motores do Y dividem a mesma saída |
| Spindle | Tecmaf 3 CV | Inversor parametrizado pela plaqueta |
| Sensores | Indutivos e capacitivos | NPN; indutivos para os limites |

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

- [ ] A tabela de uso estiver preenchida
- [ ] A altura de 70 cm estiver esclarecida
- [ ] 6,10 m com emenda ou 6,00 m estiver decidido
- [ ] A estrutura estiver validada por profissional
- [ ] Peso do pórtico e margem dos motores estiverem calculados
- [ ] O CAD mostrar os cursos sem colisão
- [ ] As decisões estiverem no [diário](../diario/README.md)

---

[← Etapa 1: Segurança](01-seguranca.md) · [Início](../README.md) · [Etapa 3: Lista de materiais →](03-materiais.md)

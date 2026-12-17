# Eixo Z pronto para montar

Tudo do Z em uma página: peças, ligação, parâmetros, montagem e testes. **Ainda não foi testado em uma máquina real:** siga os testes na ordem.

## 1. Conjunto final

| Item | Escolha | Situação |
|---|---|---|
| Fuso | Esferas 1605 × 300 mm, com BK12 e BF12 | ✅ já tem |
| Guias | HGR20 de 1 m, com 4 patins | ✅ já tem |
| Driver | Applied Motion **STR8** | ✅ já tem |
| Fonte | 48 VCC, 25 A | ✅ já tem |
| Motor | [Kalatec **KTC-HT23-401-BRAKE**](https://www.kalatec.com.br/motor-de-passo-nema-23-com-freio/): NEMA 23, 1,9 N·m, **com freio de 24 V** | 🛒 comprar |
| Redutor | **Nenhum:** motor direto no fuso | ✅ |
| Acoplamento | Flexível, **6,35 mm × 10 mm**, para 2 N·m ou mais | 🛒 comprar |
| Suporte | Para motor NEMA 23, alinhado com a altura do BK12 | 🛒 comprar ou fabricar |

**Por que este motor:** o STR8 tem uma posição feita para o HT23-401, com a mesma corrente e a mesma inércia. E ele já vem com o freio que faltava.

**Por que sem redutor:** o Z fica até dez vezes mais rápido que com o 10:1, e a força máxima fica abaixo do limite do fuso.

O NEMA 23 de 20 kgf·cm e o redutor de 10:1 ficam de **reserva**.

### As contas

| Dado | Valor |
|---|---|
| Passos por mm | 2000 pulsos ÷ 5 mm = **400** |
| Menor movimento | 0,0025 mm |
| Força máxima, com corrente em 80% | Cerca de 1.700 N, contra 7.600 N de carga dinâmica do fuso |
| Força para segurar 20 kg | Cerca de 200 N |
| Carga que o freio de 2 N·m segura no fuso | Cerca de 2.500 N |

Pese o conjunto que sobe e desce. Se passar de **40 kg**, refaça as contas.

## 2. Ligar o motor no STR8

O motor tem 8 fios. Use a **ligação paralela**, unindo os fios de dois em dois:

| Borne do STR8 | Fios do motor |
|---|---|
| `A+` | Vermelho **e** preto/branco |
| `A-` | Preto **e** vermelho/branco |
| `B+` | Verde **e** amarelo/branco |
| `B-` | Amarelo **e** verde/branco |

> Se as cores do seu motor forem outras, **não ligue** e pergunte à Kalatec. Os fios do freio são separados destes. Fonte: [esquema da Kalatec](https://www.kalatec.com.br/wp-content/uploads/2019/12/Como-ligar-o-motor-de-passo-kalatec.pdf).

| Outros bornes | Ligar em |
|---|---|
| `V+` e `V-` | Fonte de 48 V, com fusível de 6,25 A no `V+` |
| `STEP+`, `STEP-` | `ZP+`, `ZP-` da DDCS |
| `DIR+`, `DIR-` | `ZD+`, `ZD-` da DDCS |
| `EN+`, `EN-` | Nada: acionar esta entrada **desliga** o motor |
| `FAULT+`, `FAULT-` | Relé de falha, como na seção 4 |

## 3. Chaves do STR8

Ajuste com o driver **desligado**:

| Chave | Posição | Resultado |
|---|---|---|
| `MOTOR` (seletor) | **6** | HT23-401 em paralelo |
| `SW1`, `SW2` | **off, on** | Corrente em 80%: 4 A de pico |
| `SW3` | **off** | Carga leve para o motor |
| `SW4` | **off** | 90% da corrente com o Z parado |
| `SW5`, `SW6`, `SW7` | **on, on, off** | 2000 pulsos por volta |
| `SW8` | **off** | Autoteste desligado |

> ⚠️ A posição `6` é **só** para o HT23-401. Ela passa corrente demais para o NEMA 23 de 4 fios.

## 4. Ligar o freio

O freio **solta com 24 V** e **trava sem energia**. São precisos três relés de 24 V:

| Relé | Função |
|---|---|
| `KS` | Contato auxiliar do circuito de segurança: fecha só com a máquina liberada |
| `KF` | Falha do STR8 |
| `KT` | Temporizador de 1 s ao ligar |

```mermaid
flowchart LR
    P["+24 V"] --> KS["Contato KS<br/>aberto em repouso"]
    KS --> KF["Contato KF<br/>fechado em repouso"]
    KF --> BT["Bobina do KT<br/>1 s"]
    KF --> CT["Contato KT<br/>aberto em repouso"]
    CT --> F["Freio do Z<br/>0,16 A"]
    BT --> N["0 V"]
    F --> N
```

1. Ao liberar a máquina, o STR8 segura o Z e, 1 s depois, o freio solta.
2. Na emergência, na falta de energia ou na falha do STR8, o freio trava na hora.
3. Bobina do `KF`: +24 V → bobina → `FAULT+`; `FAULT-` → 0 V. O limite é de 80 mA.
4. Use outro contato do `KF` no circuito de parada da máquina.
5. Coloque diodo nas bobinas do `KF` e do freio. Confira se o freio tem polaridade.

O `KS` precisa cair junto com os 48 V dos drivers. **O responsável pela NR-12 valida este circuito.** O freio segura o Z, mas não libera trabalho embaixo dele: use sempre um calço.

## 5. Parâmetros da DDCS

| Parâmetro | Função | Valor para começar | Depois dos testes |
|---|---|---|---|
| `#36` | Passos por mm do Z | **400** | Conforme a calibração |
| `#102` | Velocidade manual do Z | 600 mm/min | 1000 |
| `#43` | Velocidade manual máxima do Z | 1000 mm/min | 2000 |
| `#78` | Velocidade máxima ao subir | 600 mm/min | 1500 |
| `#79` | Velocidade máxima ao descer | 600 mm/min | 1000 |
| `#47` e `#265` | Aceleração e freada do Z | 100 mm/s² | 100 |
| `#2031` | Respeitar a aceleração de cada eixo | 1 | 1 |
| `#15` | Usar a velocidade do G-code | **0** | 0 |
| `#54` | Permitir *home* do Z | 1 | 1 |
| `#58` | Velocidade do *home* | 300 mm/min | 300 |
| `#66` | Sentido do *home* | **1**, para cima | 1 |
| `#85` | Recuo depois do *home* | 5 mm | 5 |
| `#402` e `#406` | Ligar os limites de baixo e de cima | 1 | 1 |
| `#62`, `#410`, `#414` | Nível dos sensores NPN NF | 1, e confira à mão | 1 |
| `#374` | Limites por software | 0 | **1**, depois do *home* |
| `#381` | Limite de cima por software | | 2 mm |
| `#377` | Limite de baixo por software | | **−150 mm**, ou menos, conforme o curso |

- **Confira o nome na tela antes de mudar.** Os números vêm da lista da [versão 2021-09-17](https://www.peterverdone.com/wp-content/uploads/2023/03/2023-03-17-CNC-DDCS-3.1-Controller-Settings.pdf) e de uma [lista de 2019](https://gitlab.com/maciej.matuszak/ddcs-hacks/-/wikis/DDCS-Parameters-and-macros); outro firmware pode mudar.
- Com `#15` em `1`, que vem de fábrica, a máquina **ignora** a velocidade do programa.
- `#374` liga o limite por software de **todos** os eixos: preencha também os de X e Y antes.
- Se o Z andar ao contrário, mude o `#392`.

## 6. Montar

1. Trave o carro do Z com um **calço**.
2. Monte o BK12 em cima, do lado do motor, e o BF12 embaixo. Não tire a castanha do fuso.
3. Gire o fuso à mão em todo o curso. Se prender, realinhe antes de continuar.
4. Fixe o motor no suporte, na mesma altura do BK12.
5. Coloque o acoplamento, sem forçar o eixo. Deixe 1 a 2 mm entre as pontas.
6. Instale os dois sensores e batentes de borracha depois deles.
7. Meça o curso real e anote.

## 7. Testar, nesta ordem

Só passe ao próximo se o anterior der certo. Spindle desligado e sem fresa.

| Nº | Teste | Está certo se |
|---|---|---|
| 1 | Motor **fora do fuso**: ligue com `SW8` em on | Gira duas voltas para cada lado. Depois, volte para off |
| 2 | Freio sem energia, motor fora do fuso | O eixo não gira à mão |
| 3 | Freio com 24 V e driver desligado | O eixo gira livre |
| 4 | Monte no fuso, com calço, e ligue | O freio solta 1 s depois e o Z não desce |
| 5 | Aperte a emergência e desligue a energia | O Z desce menos de 0,1 mm, medido com relógio |
| 6 | Acione cada sensor à mão | A entrada certa muda na tela |
| 7 | Mova 1 mm | Z+ **sobe** |
| 8 | Acione cada limite com o Z em movimento lento | O Z para |
| 9 | *Home* do Z, cinco vezes | Para sempre no mesmo ponto, com até 0,02 mm |
| 10 | Comande 50 mm e meça | Corrija o `#36` pela [calibração](../docs/08-calibracao.md) |
| 11 | Rode [`00-eixo-z.nc`](../gcode/testes/00-eixo-z.nc) | Volta ao zero com até 0,02 mm |
| 12 | Suba as velocidades para a segunda coluna e repita o 11 com `F1000` | Mesmo resultado, com o motor abaixo de 80 °C |

Se o teste 11 falhar, volte a velocidade, baixe a aceleração para 50 e confira o acoplamento. Se continuar, passe a corrente para 100%: `SW1` e `SW2` em off.

## 8. Em uso

- **O Z não tem encoder:** a máquina não percebe uma perda de passos. Faça o *home* ao ligar e confira a profundidade do vinco na primeira peça de cada chapa.
- Teste o freio **toda semana**: emergência com o Z no alto e um calço embaixo.

## Se não achar esse motor

A opção é o [KTC-HT23-402.8-BRAKE](https://www.kalatec.com.br/ht23-402-motor-de-passo-3nm/), de 3 N·m. Mudam quatro pontos: seletor em **7**, 4 fios, acoplamento de **8 mm × 10 mm** e freio de 1 A. Nesse caso, o ajuste do STR8 é aproximado e depende mais dos testes.

Fontes: [motor com freio](https://www.kalatec.com.br/motor-de-passo-nema-23-com-freio/) · [manual do STR8](https://assets.omega.com/manuals/MSTR4_8_SERIES.pdf) · etiqueta do driver

---

[← Parte 3: Mecatrônica](3-mecatronica.md) · [As quatro partes](README.md) · [Etapa 7: Controle →](../docs/07-controle.md)

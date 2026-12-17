# Etapa 5: Sistema de movimento

**Objetivo:** instalar guias, cremalheiras, fuso e motores sem pontos duros.

## 1. Guias lineares

O Y usa uma linha de cerca de 6 m em cada lado; o X usa duas guias de cerca de 2 m.

1. Limpe o apoio e instale a **guia mestra**, alinhada a uma referência reta.
2. Aperte do centro para as pontas, em etapas.
3. Coloque a segunda guia com os parafusos soltos.
4. Percorra o curso com o carro e ajuste o paralelismo e a altura.
5. Aperte e confira de novo.

O carro deve correr com a mesma força em todo o curso. Se prender, há desalinhamento.

### Emendas das guias

1. Junte extremidades preparadas para emenda, na ordem marcada pelo fabricante. As guias HGR20 vêm em até 4 m: use 4 + 2 m de um lado e 2 + 4 m do outro, com parafusos M5.
2. Alinhe a junta com uma barra retificada ou gabarito.
3. Desencontre as emendas dos lados esquerdo e direito.
4. Passe o patim devagar: não pode haver degrau nem batida.

## 2. Cremalheira helicoidal de X e Y

1. Confira se pinhão e cremalheira têm hélices opostas e o mesmo módulo: o pinhão desta máquina é de hélice **esquerda**, então a cremalheira deve ser **direita**.
2. No Y, a cremalheira vai **em cima** da longarina, com os dentes para fora, conforme o [desenho](../hardware/cad/base-e-portico.md#o-que-já-está-certo). Instale a primeira peça paralela à guia. Na emenda, use como gabarito um pedaço de cremalheira com a hélice **oposta**, encaixado sobre a junta.
3. Aperte e siga para a próxima peça.
4. Trave o pinhão no sentido do eixo: a hélice o empurra de lado. Monte motor e pinhão em uma placa ajustável.
5. Aproxime o pinhão até quase eliminar a folga, sem forçar. Um conjunto com mola pode manter o contato.
6. Percorra todo o curso e procure pontos apertados, principalmente nas emendas.

> Proteja pinhões e cremalheiras: eles puxam dedos, cabelo e roupa.

## 3. Esquadro do pórtico

Os dois motores do Y recebem o mesmo comando, e a controladora não corrige o esquadro sozinha. Por isso, os batentes são a referência.

1. Desengate os pinhões do Y e encoste o pórtico em batentes iguais nos dois lados.
2. Confira o esquadro com as guias.
3. Engate os dois pinhões sem mover o pórtico.

Em uma ponte tão larga, um lado adiantado pode travar ou danificar o conjunto. Nunca mova o pórtico por um lado só.

## 4. Eixo Z

1. Instale as guias do Z. Use quatro patins, afastados entre si.
2. Monte o fuso com o mancal fixo (**BK12**) no lado do motor e o de apoio (**BF12**) no outro. **Não tire a castanha do fuso:** as esferas caem.
3. Alinhe a castanha nos dois extremos antes de apertar.
4. Una motor e fuso com o acoplamento, sem esforço lateral. O eixo do motor tem 6,35 mm e a ponta do fuso costuma ter 10 mm: meça os dois. Sequência completa em [Eixo Z pronto para montar](../maquina/eixo-z.md).
5. **Apoie o Z por baixo** ao instalar o spindle. Desligado, ele pode cair.

> Não mova os eixos rapidamente à mão com os motores ligados aos drivers: o motor funciona como gerador e pode danificá-los.

## 5. Conferir o esquadro

| Verificação | Como medir |
|---|---|
| X com Y | Percorra um esquadro preso à mesa com o relógio |
| Z com a mesa | Encoste o relógio em um esquadro vertical e mova Z |
| Folga em X e Y | Empurre o carro nos dois sentidos com o pinhão travado |

## 6. Cabos e lubrificação

- Use esteira porta-cabos e respeite o raio mínimo de curvatura.
- Lubrifique guias, cremalheiras e fuso conforme o fabricante. O cavaco gruda na graxa: use proteções.
- Dimensione a esteira do Y para cerca de 5,6 m de curso.

## Só avance quando

- [ ] X e Y percorrerem todo o curso sem prender
- [ ] Pinhões e emendas passarem sem batida
- [ ] O Z não descer sozinho, com a máquina desligada
- [ ] Os desvios medidos estiverem no diário

---

[← Etapa 4: Estrutura mecânica](04-estrutura.md) · [Início](../README.md) · [Etapa 6: Elétrica e ligações →](06-eletronica.md)

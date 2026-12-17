# Parte 1: Mecânica

Tudo o que sustenta, guia e transmite o movimento. Medidas externas: **2,20 m de frente × 6,10 m de comprimento**. A base tem **0,70 m** de altura e o topo da placa do Z fica a **1,16 m** no [desenho v01](../hardware/cad/base-e-portico.md), que terá uma v02.

## Componentes

### Estrutura

| Item | Função | Situação |
|---|---|---|
| Base (longarinas, travessas e pés) | Sustentar a mesa e as guias do Y | ✅ metalon galvanizado 100 × 100 × 3 mm |
| Barra chata de reforço sob guias e cremalheiras | Dar apoio e rosca, que o tubo fino não oferece | ➕ |
| Pés niveladores e fixação ao piso | Nivelar e impedir deslocamento | ➕ |
| Laterais e travessa do pórtico | Levar o carro do X sobre a mesa | ✅ mesmo metalon · travessa com **dois tubos**, a incluir no desenho v02 |
| Carro do X e placa do Z | Unir X, Z e spindle | 🔎 |
| Mesa e chapa de sacrifício | Apoiar o ACM por inteiro | 🔎 [apoios a cada 0,5 m, a incluir no desenho v02](../hardware/cad/base-e-portico.md#o-que-corrigir-antes-de-cortar) |
| Batentes mecânicos nos dois fins de cada eixo | Segurar o eixo se o sensor falhar | ➕ |

| Dado do metalon | Valor |
|---|---|
| Seção e parede | 100 × 100 mm, **3 mm** |
| Material | Aço **galvanizado** |
| Barras | 6, de 6 m; cerca de 55 kg cada, sem contar o zinco |

### Cuidados com este tubo

- **⚠️ Soldar galvanizado solta fumaça de zinco, que faz mal.** Remova o zinco perto da solda, trabalhe com ventilação ou exaustão e use respirador próprio para fumos metálicos.
- Depois da solda, refaça a proteção com tinta rica em zinco.
- **Não confie em rosca na parede de 3 mm.** Solde uma barra chata de 8 a 10 mm sob as guias e as cremalheiras e faça a rosca nela.
- Solde em trechos curtos e alternados, para empenar menos.
- **Travessa do pórtico:** dois tubos, um sobre o outro. [Veja a conta](../docs/02-projeto.md#travessa-do-pórtico).

### Guias lineares e patins

| Eixo | Guias | Patins | Situação |
|---|---|---|---|
| X | 2 de 2 m | 4 | ✅ |
| Y | 2 linhas de 6 m: 4 m + 2 m cada | 4 | ✅ |
| Z | 2 de 0,50 m | 4 | ✅ |

| Peça | Dados |
|---|---|
| [Guia HGR20](https://loja.tecmaf.com.br/movimentacao-linear/guia-linear-patim/guia-linear-20mm-hgr20-barra-de-4-metros) | 20 mm, barras de até 4 m, parafusos **M5**, 2,21 kg/m |
| [Patim com aba HGW-20CC](https://loja.tecmaf.com.br/movimentacao-linear/patim-com-aba/patim-com-aba-20mm-blindado) | Blindado, com bico para graxa |

**Há 17 m de guia e 12 patins:** 4 m no X, 12 m no Y e 1 m no Z, com 4 patins em cada eixo. As quantidades estão completas.

**Emendas do Y:** monte um lado com 4 + 2 m e o outro com 2 + 4 m, para as emendas não ficarem uma em frente à outra.

### Cremalheira helicoidal com pinhão

| Item | Quantidade esperada | Situação |
|---|---|---|
| [Cremalheira helicoidal](https://loja.tecmaf.com.br/movimentacao-linear/cremalheira-helicoidal/cremalheira-helicoidal-furada-modulo-1-5-q8) do Y | 6 barras de 2 m, 3 por lado | ✅ |
| A mesma cremalheira no X | 1 barra de 2 m | ❌ **falta comprar** |
| [Pinhão helicoidal](https://loja.tecmaf.com.br/movimentacao-linear/engrenagem-helicoidal/engrenagem-helicoidal-modulo-1-5-24-dentes) | 3: um no X, dois no Y | ✅ modelo · 🔎 quantidade |
| Redutor no X e no Y | Não usa | ✅ motor direto no pinhão |
| Suporte ajustável do pinhão | 3 | ➕ |

| Dado | Cremalheira TMA-CHF-M1.5-Q8 | Pinhão TMA-PH-M1.5-Z24 |
|---|---|---|
| Módulo | 1,5 | 1,5 |
| Medidas | 17 × 17 × 2000 mm, furada | 24 dentes, Ø primitivo 38,06 mm, Ø externo 41,07 mm |
| Hélice | 🔎 não informada; precisa ser **direita** | **Esquerda** |
| Qualidade e material | Q8, aço 1045 | 🔎 |
| Furo | Para parafusos de fixação | 10 mm, pode ser aberto até 20 mm |
| Peso | 4 kg por barra | 210 g |

> O furo de 10 mm do pinhão é menor que o eixo usual de um motor NEMA 34 (14 mm). Meça o eixo antes de mandar usinar furo e chaveta.

### Fusos

| Item | Função | Situação |
|---|---|---|
| [Fuso de esferas 1605, 300 mm](https://www.mercadolivre.com.br/fuso-esfera-1605-x-300mm---castanha--suporte--bkbf-12/up/MLBU3101159399) | Subir e descer o spindle | ✅ |
| Castanha e suporte | Ligar o fuso ao carro; vêm no conjunto | ✅ |
| Mancais BK12 (fixo) e BF12 (apoio) | Segurar o fuso; vêm no conjunto | ✅ |
| Motor | Direto no fuso, sem redutor, com freio | 🛒 [eixo Z](eixo-z.md) |
| Acoplamento | Unir o eixo de 6,35 mm do motor à ponta de 10 mm do fuso | 🛒 |
| Suporte do motor NEMA 23 | Alinhar o conjunto com o BK12 | ➕ |

| Dado | Valor | Situação |
|---|---|---|
| Diâmetro e avanço | 16 mm e 5 mm por volta | ✅ |
| Comprimento | 300 mm, incluindo as pontas usinadas | 🔎 confirmar |
| Ponta do lado do motor | 10 mm de diâmetro, 15 mm de comprimento | 🔎 [ficha de fuso equivalente](https://www.upload.sorotec.de/doku/manuals/Datasheet_Ball_Spindles_en_Soro.pdf) |
| Carga dinâmica | 7,6 kN | 🔎 mesma ficha |
| Precisão | C7, cerca de 0,05 mm em 300 mm | 🔎 fusos equivalentes |

O fuso de 300 mm confirma o uso no Z. X e Y usam cremalheira.

### Curso real do Z

O curso é bem menor que os 300 mm do fuso:

```
rosca  = 300 − 15 − 39 − 11 (pontas usinadas) = 235 mm
curso  = 235 − 50 (castanha) = 185 mm
na prática, com folga para sensores e batentes: cerca de 160 mm
```

Uma loja informa [210 mm de deslocamento máximo](https://www.casadomecanico.com.br/fuso-de-esferas-sfu-1605-300mm-com-castanha-22119-p29800) para um fuso parecido. **Meça o seu antes de fechar o projeto do Z.** Para ACM, 160 mm devem bastar, desde que sobre altura para trocar a fresa e passar sobre os grampos.

### Complementos

| Item | Função | Situação |
|---|---|---|
| Esteiras porta-cabos do X e do Y | Guiar os cabos em movimento | ➕ |
| Lubrificação | Guias, cremalheira e fuso | ➕ |
| Coberturas de pinhão, cremalheira e fuso | Evitar enrosco e cavaco; exigência da [NR-12](4-nr12.md) | ➕ |
| Coifa de aspiração no spindle | Retirar cavaco | ➕ |

## Cuidados com a cremalheira helicoidal

1. **Cremalheira e pinhão têm hélices de sentidos opostos**, com o mesmo módulo e o mesmo ângulo. Pinhão de dentes retos não serve.
2. **A hélice empurra o pinhão de lado.** O pinhão precisa de trava axial, e, sem redutor, o esforço vai para o **eixo do motor**: cerca de 100 N quando o pinhão empurra com 283 N. Um motor parecido aceita só 60 N nesse sentido: [veja a conta](../docs/02-projeto.md#motores-de-x-e-y) e prefira apoiar o pinhão em um mancal próprio.
3. **Nas emendas**, use um pedaço de cremalheira com a hélice **oposta** como gabarito, encaixado sobre a junta.
4. **O passo é diferente do de dentes retos** quando o módulo informado é o normal:

```
avanço por volta do pinhão = π × módulo × dentes ÷ cos(ângulo da hélice)
com as peças desta máquina = π × 1,5 × 24 ÷ cos(19°31′42″) = 120,00 mm
```

| Exemplo | Conta | Avanço por volta |
|---|---|---|
| Se fosse de dentes retos, 24 dentes | π × 1,5 × 24 | 113,10 mm |
| Helicoidal, 24 dentes, 19°31′42″ | 113,10 ÷ 0,9425 | **120,00 mm** |

Usar a conta errada daria um erro de cerca de 6% nas peças. O ângulo vem de outra versão do mesmo pinhão na loja; o anúncio do seu não o informa.

**Para conferir na peça:** conte os dentes da barra. Com esse ângulo, cada dente avança 5 mm e a barra de 2 m tem **400 dentes**.

## Dados para confirmar

- [x] Tubo da base
- [x] Quantidade: 6 barras de metalon e 6 de cremalheira
- [ ] Comprar 1 barra de cremalheira para o X e 3 de metalon
- [x] Correções do [desenho v01](../hardware/cad/base-e-portico.md) aprovadas
- [ ] Desenho v02
- [x] Base: longarinas de 5,90 m e fechamentos nas pontas
- [ ] Peso do pórtico completo, com spindle (6,5 kg) e motores (cerca de 19 kg no total)
- [x] Guias e patins: 17 m e 12 un
- [x] Módulo e número de dentes do pinhão
- [ ] Hélice direita na cremalheira e 400 dentes por barra
- [ ] Diâmetro do eixo do motor, para o furo do pinhão
- [x] Diâmetro e passo do fuso
- [ ] Curso real do Z e diâmetro da ponta do fuso
- [x] Altura da base: 0,70 m, sem os pés niveladores

## Como montar

[Etapa 4: Estrutura](../docs/04-estrutura.md) · [Etapa 5: Movimento](../docs/05-movimento.md) · [Cálculos](../docs/02-projeto.md)

---

[As quatro partes](README.md) · [Parte 2: Elétrica →](2-eletrica.md)

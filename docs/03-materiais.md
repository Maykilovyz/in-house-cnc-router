# Etapa 3: Lista de materiais

**Objetivo:** confirmar as peças que já existem e completar o que falta.

A lista completa está em [`hardware/lista-de-materiais.csv`](../hardware/lista-de-materiais.csv). Ela segue as [quatro partes da máquina](../maquina/README.md). **Modelo informado** quer dizer que já há anúncio ou código; **Informado**, que falta o modelo; **Comprado; falta parte**, que a quantidade não basta; **A comprar**, que a decisão já foi tomada; **A confirmar** é um complemento sugerido.

## O que anotar de cada peça

Uma foto nítida da etiqueta costuma bastar.

| Peça | Anotar |
|---|---|
| Guias e patins | Quantidade |
| Cremalheira | Sentido da hélice e dentes por barra |
| Pinhão | Furo final, conforme o eixo do motor |
| Fuso | Curso real e diâmetro da ponta |
| Motores | Etiqueta dos quatro: 34080 ou 34120 |
| Sensores novos | Modelo: indutivo, NPN, NF, 24 VCC |
| DDCS V3.1 | Versão do firmware |
| Spindle | Plaqueta completa e tensão da ventoinha |
| Inversor | Etiqueta completa |
| Fontes de 24 V | Corrente e quantidade |

## Compatibilidades para conferir

- 🔎 **Cremalheira e pinhão:** ambos de módulo 1,5; o pinhão é de hélice esquerda, então a cremalheira precisa ser direita.
- **Motor, driver e encoder:** do mesmo kit ou comprovadamente compatíveis.
- ✅ **Fonte e driver:** o driver aceita de 30 a 110 VCC e a fonte é de 48 V e 25 A.
- 🛒 **Sensor e DDCS:** os PNP serão trocados por NPN NF. [Detalhes](../maquina/3-mecatronica.md).
- ⚠️ **Spindle e inversor:** 7,9 A contra 7,3 A. O inversor será mantido, com a corrente limitada e medida. [Detalhes](../maquina/2-eletrica.md).
- ✅ **Motor e driver:** 34080 com HSS86, chave `SW1` em on.
- **DDCS:** duas fontes de 24 VCC, separadas da fonte dos drivers.

Para estimar a fonte dos drivers:

```
corrente estimada = número de motores × corrente por fase × 0,67
4 motores de 6 A: 4 × 6 × 0,67 ≈ 16 A
```

A fonte de 25 A atende.

## O que falta comprar

- [ ] 1 barra de 2 m da mesma cremalheira, para o X
- [ ] Cerca de 2 barras de metalon 100 × 100 × 3 mm
- [ ] 6 sensores indutivos NPN NF
- [ ] Freio para o Z
- [ ] Acoplamento e suporte do motor do Z
- [ ] Barra chata de 8 a 10 mm, para as guias e cremalheiras
- [ ] Proteções definidas pelo engenheiro

## Ferramentas

- Básicas: chaves Allen, de fenda e de boca, ferro de solda, multímetro, trena, régua, esquadro e nível
- Para alinhar e montar: paquímetro, relógio comparador, furadeira, machos e alicate de crimpar

## Só avance quando

- [ ] Todas as peças tiverem modelo e medidas anotados
- [ ] Motor, driver e fonte forem compatíveis
- [ ] Os itens de segurança da [NR-12](../maquina/4-nr12.md) estiverem previstos

---

[← Etapa 2: Projeto e decisões](02-projeto.md) · [Início](../README.md) · [Etapa 4: Estrutura mecânica →](04-estrutura.md)

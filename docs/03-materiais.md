# Etapa 3: Lista de materiais

**Objetivo:** confirmar as peças que já existem e completar o que falta.

A lista completa está em [`hardware/lista-de-materiais.csv`](../hardware/lista-de-materiais.csv). Ela segue as [quatro partes da máquina](../maquina/README.md). **Modelo informado** quer dizer que já há anúncio ou código; **Informado**, que falta o modelo; **Comprado; falta parte**, que a quantidade não basta; **A comprar**, que a decisão já foi tomada; **A confirmar** é um complemento sugerido.

## O que anotar de cada peça

Uma foto nítida da etiqueta costuma bastar.

| Peça | Anotar |
|---|---|
| Cremalheira | Sentido da hélice e dentes por barra |
| Pinhão | Furo final, conforme o eixo do motor |
| Fuso | Curso real e diâmetro da ponta |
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
- ✅ **Motores e drivers do X e do Y:** 34120 com HSS86, `SW1` em off.
- ✅ **Motor do Z e STR8:** o HT23-401 tem posição própria no driver, a `6`. [Detalhes](../maquina/eixo-z.md).
- **DDCS:** duas fontes de 24 VCC, separadas da fonte dos drivers.

Para estimar a fonte dos drivers:

```
corrente estimada = soma das correntes por fase × 0,67
3 motores de 6 A e 1 de 4,2 A: (18 + 4,2) × 0,67 ≈ 15 A
```

A fonte de 25 A atende.

## O que falta comprar

- [ ] 1 barra de 2 m da mesma cremalheira, para o X
- [ ] Metalon galvanizado 100 × 100 × 3 mm: 2 barras para o [desenho atual](../hardware/cad/base-e-portico.md#quantidade-de-metalon) ou 3 com as correções
- [ ] Tubo para os apoios da mesa: 3 barras, a confirmar com o engenheiro
- [ ] 6 sensores indutivos NPN NF
- [ ] Motor do Z com freio: [Kalatec KTC-HT23-401-BRAKE](https://www.kalatec.com.br/motor-de-passo-nema-23-com-freio/)
- [ ] Para o Z: fusível de 6,25 A, 2 relés de 24 V e 1 temporizador de 1 s
- [ ] Cabo de emergência: 2 chaves WEG CEC-ME31A, 2 kits de 10 m e 2 molas de segurança
- [ ] Acoplamento flexível de 6,35 × 10 mm e suporte NEMA 23, para o Z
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

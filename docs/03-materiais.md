# Etapa 3: Lista de materiais

**Objetivo:** confirmar as peças que já existem e completar o que falta.

A lista completa está em [`hardware/lista-de-materiais.csv`](../hardware/lista-de-materiais.csv). Ela segue as [quatro partes da máquina](../maquina/README.md). **Informado** quer dizer que você já citou a peça e falta o modelo; **A confirmar** é um complemento sugerido.

## O que anotar de cada peça

Uma foto nítida da etiqueta costuma bastar.

| Peça | Anotar |
|---|---|
| Guias e patins | Modelo, comprimento, quantidade, emendas |
| Cremalheira e pinhão | Módulo, ângulo e sentido da hélice, dentes, furo |
| Redutor | Relação, eixo e flange |
| Fuso | Diâmetro, avanço por volta, comprimento |
| Motores | Modelo, torque, corrente, pulsos do encoder, freio |
| Drivers | Modelo, tensão mínima e máxima, saída de alarme |
| Sensores | NPN ou PNP, NA ou NF, tensão, distância de detecção |
| DDCS V3.1 | 3 ou 4 eixos, versão do firmware |
| Spindle | Plaqueta completa, refrigeração, pinça |
| Inversor | Modelo, entrada e saída |
| Fontes | Tensão, corrente e quantidade |

## Compatibilidades para conferir

- **Cremalheira e pinhão:** mesmo módulo e ângulo, hélices opostas.
- **Motor, driver e encoder:** do mesmo kit ou comprovadamente compatíveis.
- **Fonte e driver:** tensão dentro da faixa, com margem.
- **Sensor e DDCS:** NPN, 24 VCC.
- **Spindle e inversor:** tensão, corrente e frequência da plaqueta.
- **DDCS:** duas fontes de 24 VCC, separadas da fonte dos drivers.

Para estimar a fonte dos drivers:

```
corrente estimada = número de motores × corrente por fase × 0,67
```

## Ferramentas

- Básicas: chaves Allen, de fenda e de boca, ferro de solda, multímetro, trena, régua, esquadro e nível
- Para alinhar e montar: paquímetro, relógio comparador, furadeira, machos e alicate de crimpar

## Só avance quando

- [ ] Todas as peças tiverem modelo e medidas anotados
- [ ] Motor, driver e fonte forem compatíveis
- [ ] Os itens de segurança da [NR-12](../maquina/4-nr12.md) estiverem previstos

---

[← Etapa 2: Projeto e decisões](02-projeto.md) · [Início](../README.md) · [Etapa 4: Estrutura mecânica →](04-estrutura.md)

# Parte 1: Mecânica

Tudo o que sustenta, guia e transmite o movimento. Medidas externas: **2,20 m × 6,10 m × 0,70 m**.

## Componentes

### Estrutura

| Item | Função | Situação |
|---|---|---|
| Base (longarinas, travessas e pés) | Sustentar a mesa e as guias do Y | 🔎 seção dos tubos |
| Pés niveladores e fixação ao piso | Nivelar e impedir deslocamento | ➕ |
| Laterais e travessa do pórtico | Levar o carro do X sobre a mesa | 🔎 seção e peso |
| Carro do X e placa do Z | Unir X, Z e spindle | 🔎 |
| Mesa e chapa de sacrifício | Apoiar o ACM por inteiro | 🔎 |
| Batentes mecânicos nos dois fins de cada eixo | Segurar o eixo se o sensor falhar | ➕ |

### Guias lineares e patins

| Eixo | Guias | Patins | Situação |
|---|---|---|---|
| X | 2, de cerca de 2 m | 4 | 🔎 modelo e comprimento |
| Y | 2 linhas, de cerca de 6 m | 4 | 🔎 modelo e emendas |
| Z | 2, conforme o curso | 4 | 🔎 modelo |

As quantidades são as usuais para este tipo de pórtico. Confirme com as peças que você tem.

### Cremalheira helicoidal com pinhão

| Item | Quantidade esperada | Situação |
|---|---|---|
| Cremalheira helicoidal do Y | Cerca de 12 m, 6 m por lado | 🔎 módulo, ângulo e sentido da hélice |
| Cremalheira helicoidal do X | Cerca de 2 m | 🔎 idem |
| Pinhão helicoidal | 3: um no X, dois no Y | 🔎 dentes, módulo e furo |
| Redutor | 3 | 🔎 existe? Qual a relação? |
| Suporte ajustável do pinhão | 3 | ➕ |

### Fusos

| Item | Função | Situação |
|---|---|---|
| Fuso do Z | Subir e descer o spindle | 🔎 tipo, diâmetro e passo |
| Castanha e suporte | Ligar o fuso ao carro | 🔎 |
| Mancais fixo e de apoio | Segurar o fuso | 🔎 |
| Acoplamento | Unir motor e fuso | 🔎 |

Estamos considerando fuso **só no Z**, com cremalheira no X e no Y. Se houver fuso em outro eixo, as contas mudam.

### Complementos

| Item | Função | Situação |
|---|---|---|
| Esteiras porta-cabos do X e do Y | Guiar os cabos em movimento | ➕ |
| Lubrificação | Guias, cremalheira e fuso | ➕ |
| Coberturas de pinhão, cremalheira e fuso | Evitar enrosco e cavaco; exigência da [NR-12](4-nr12.md) | ➕ |
| Coifa de aspiração no spindle | Retirar cavaco | ➕ |

## Cuidados com a cremalheira helicoidal

1. **Cremalheira e pinhão têm hélices de sentidos opostos**, com o mesmo módulo e o mesmo ângulo. Pinhão de dentes retos não serve.
2. **A hélice empurra o pinhão de lado.** O pinhão precisa de trava axial, e os rolamentos do redutor devem suportar esse esforço.
3. **Nas emendas**, use um pedaço de cremalheira com a hélice **oposta** como gabarito, encaixado sobre a junta.
4. **O passo é diferente do de dentes retos** quando o módulo informado é o normal:

```
avanço por volta do pinhão = π × módulo × dentes ÷ cos(ângulo da hélice)
```

| Exemplo | Conta | Avanço por volta |
|---|---|---|
| Dentes retos, módulo 1,5, 20 dentes | π × 1,5 × 20 | 94,25 mm |
| Helicoidal, mesmos dados, 19°31′42″ | 94,25 ÷ 0,9425 | **100,00 mm** |

Usar a conta errada daria um erro de cerca de 6% nas peças. Confirme no catálogo se o módulo é normal ou transversal.

## Dados para confirmar

- [ ] Seção dos tubos da base e do pórtico
- [ ] Peso do pórtico completo
- [ ] Modelo e comprimento das guias
- [ ] Módulo, ângulo e número de dentes
- [ ] Relação do redutor, se houver
- [ ] Diâmetro e passo do fuso
- [ ] Se 70 cm é a altura da mesa ou a altura total

## Como montar

[Etapa 4: Estrutura](../docs/04-estrutura.md) · [Etapa 5: Movimento](../docs/05-movimento.md) · [Cálculos](../docs/02-projeto.md)

---

[As quatro partes](README.md) · [Parte 2: Elétrica →](2-eletrica.md)

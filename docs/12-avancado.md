# Etapa 12: Melhorias avançadas

**Objetivo:** evoluir com base em medições. Escolha a melhoria que ataca a sua limitação atual.

## Por onde começar

| Limitação | Melhoria |
|---|---|
| Troca de fresa demorada | Sonda de Z e sensor de ferramenta |
| Vibração e acabamento ruim | Reforço do pórtico e do Z |
| Folga na cremalheira | Pinhão com mola, redutor planetário 4:1 de baixa folga |
| Motores limitam a produção | Servomotores |
| Pó em todo lugar | Dust shoe e enclausuramento |
| Peças longas ou cilíndricas | Quarto eixo |

## Caminho sugerido

### Nível 1: produtividade

- **Sonda de Z:** encontra o topo da peça usando a entrada `PROBE` e a função de sonda da DDCS. Desconte a espessura da placa e teste o contato antes de cada uso.
- **Dust shoe:** escova e aspiração em volta da fresa. Cuide da eletricidade estática na mangueira.
- **Mesa com fixações:** insertos, trilhos em T ou vácuo. Em uma mesa de 6 m, divida o vácuo em zonas.

### Nível 2: rigidez

1. Meça a flexão com o teste da [etapa 4](04-estrutura.md).
2. Encontre a parte que mais se move: Z, travessa, laterais ou base.
3. Reforce só essa parte e meça outra vez.

### Nível 3: controle

- Mapa de altura da mesa, para manter a profundidade do vinco
- Manípulo (MPG) para ajustar o zero perto da peça, sem substituir a emergência
- Controladora com eixo duplo, para alinhar o pórtico pelo homing
- Contador de horas do spindle e das fresas

### Nível 4: produção

- Encaixe automático de peças na chapa (*nesting*)
- Vácuo por zonas, ligado pelo programa
- Servomotores, se a medição mostrar que os motores são o limite

### Nível 5: alumínio maciço

É bem mais exigente que o ACM, com uma travessa de 2 m. Só tente com folga baixa, boa rigidez e retirada de cavaco.

- Fresa de **1 corte**, própria para alumínio e curta
- Ponto inicial com 4 mm: 16.000 rpm, 0,02 mm por dente = **320 mm/min**
- Passes de 0,2 mm, com entrada em rampa
- Ar ou lubrificação mínima, sem inundar a mesa de MDF
- Se o alumínio grudar na fresa, pare

Nunca misture cavaco de alumínio e pó de madeira no mesmo aspirador: há risco de incêndio.

### Nível 6: quarto eixo e automação

Eixo rotativo usa a saída A, se a sua DDCS for de 4 eixos. A troca automática de ferramentas exige outro spindle, ar comprimido e sensores próprios.

## Como registrar uma melhoria

1. **Problema:** o que a máquina não consegue fazer?
2. **Medição antes:** qual é o número atual?
3. **Mudança:** uma por vez.
4. **Medição depois:** melhorou quanto?
5. **Decisão:** manter, ajustar ou desfazer.

---

[← Etapa 11: Manutenção e problemas](11-manutencao.md) · [Início](../README.md)

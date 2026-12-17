# Etapa 9: Spindle e fresas

**Objetivo:** colocar o spindle Tecmaf de 3 CV para funcionar e calcular o corte de ACM.

## Inversor

1. **Antes de ligar o spindle**, ajuste o inversor para 220 V e **300 Hz**. A tabela de parâmetros e o aviso sobre a corrente estão na [parte 2](../maquina/2-eletrica.md).
2. Confira o sentido de rotação, sem fresa.
3. Confirme que a ventoinha do spindle gira **antes** de ligá-lo e mantenha a ventilação livre.
4. Configure aceleração suave.
5. Todo dia, faça o pré-aquecimento sem carga: **50% por 2 min, 75% por 2 min e 100% por 1 min**.
6. Não passe de 18.000 rpm nem da rotação máxima da fresa. Para baixas rotações contínuas, consulte a Tecmaf.

O spindle usa pinça **ER20** e vem com as de 3, 4 e 6 mm. Limpe pinça, porca e eixo antes de montar a fresa.

## Fresas para ACM

| Operação | Fresa |
|---|---|
| Cortar letras e contornos | 1 corte, para alumínio ou ACM, 3 ou 4 mm |
| Vinco para dobrar | V de 90°, própria para ACM, com ponta plana |
| Furos | A mesma de 1 corte, em espiral |

A fresa limita o canto interno: com 3 mm, o menor raio é 1,5 mm. Deixe o mínimo possível da fresa para fora.

## Calcular o avanço

```
avanço (mm/min) = rpm × número de cortes × avanço por dente (mm)
18.000 × 1 × 0,05 = 900 mm/min
```

## Pontos de partida

Valores para iniciar testes em retalho; a tabela do fabricante da fresa tem prioridade.

| Operação | Fresa | rpm | Avanço | Profundidade |
|---|---|---|---|---|
| Corte de ACM | 3 mm, 1 corte | 18.000 | 900 mm/min | 1 mm por passe |
| Teste em MDF | 6 mm, 2 cortes | 16.000 | 1.600 mm/min | 1 a 2 mm por passe |

Para a chapa de 5 mm, são cerca de seis passes de 1 mm. Use fresa com pelo menos 6 mm de corte.

Entre no material em rampa. No último passe, avance só cerca de 0,2 mm na mesa.

## Vinco para dobra

O V atravessa a lâmina de alumínio de trás e parte do núcleo. A lâmina da frente, com um pouco de núcleo, fica intacta e vira a dobra.

Comece deixando cerca de **0,8 mm** no fundo:

```
profundidade = espessura − 0,8
chapa de 5 mm: 5 − 0,8 = 4,2 mm
```

Faça o teste em retalho e siga o fabricante da chapa. Um erro de 0,2 mm na altura já muda um quarto do material que sobra. Como a profundidade é crítica, a mesa precisa estar plana e a chapa bem apoiada.

## Lendo o corte

| Sinal | Causa provável | Ajuste |
|---|---|---|
| Plástico derretido | Calor | Reduzir rpm ou aumentar avanço; retirar cavaco |
| Rebarba no alumínio | Fresa cega, chapa solta | Trocar fresa, melhorar fixação |
| Vibração, chiado | Chapa sem apoio, passe fundo | Apoiar, reduzir profundidade |
| Contorno ondulado | Folga no pinhão, aceleração alta | Ajustar encaixe, reduzir aceleração |
| Cheiro de queimado | Atrito | **Parar** e verificar a fresa |

> Não corte PVC: o aquecimento pode liberar gases tóxicos e corrosivos.

## Só avance quando

- [ ] O spindle girar no sentido certo, sem vibração anormal
- [ ] A refrigeração funcionar
- [ ] Os parâmetros estiverem calculados para a sua fresa

---

[← Etapa 8: Calibração](08-calibracao.md) · [Início](../README.md) · [Etapa 10: Do desenho ao primeiro corte →](10-primeiro-corte.md)

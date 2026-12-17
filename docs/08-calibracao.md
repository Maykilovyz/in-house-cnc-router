# Etapa 8: Calibração

**Objetivo:** fazer a distância pedida ser a distância percorrida. Siga a ordem, pois cada passo depende do anterior.

## 1. Passos por milímetro

1. Aproxime o eixo sempre pelo mesmo lado, para não medir a folga.
2. Zere a medição e comande uma distância longa: 1000 mm em X, 3000 mm ou mais em Y e 50 mm em Z.
3. Meça o percurso real e calcule:

```
novo valor = valor atual × distância comandada ÷ distância medida
```

Exemplo em X ou Y: 80 × 1000 ÷ 999 = **80,080**. Se o erro passar de 1%, procure antes erro de micropasso, relação do redutor, módulo, ângulo da hélice ou pinhão solto. **Erro perto de 6%** indica conta de cremalheira reta em vez de helicoidal.

Só altere se o erro for maior que a incerteza do seu instrumento.

## 2. Folga (backlash)

1. Encoste o relógio comparador no carro.
2. Avance 1 mm no sentido da ponta e zere.
3. Avance mais 1 mm, volte 1 mm e leia a diferença.

Essa diferença é a folga. Em X e Y, verifique o encaixe do pinhão, o redutor e os apertos; em Z, a castanha e os mancais. A DDCS tem parâmetros para compensar parte dela, mas corrija a mecânica primeiro.

Meça a folga no começo, no meio e no fim do Y, e perto das emendas.

## 3. Repetibilidade

Vá e volte ao mesmo ponto dez vezes e anote a leitura. Repita após o homing.

## 4. Esquadro X e Y

Marque um retângulo de 1500 × 2000 mm: cada diagonal deve medir 2500 mm. Repita nas duas pontas da mesa. Se forem diferentes, ajuste a posição de um lado do pórtico em relação ao outro.

## 5. Perpendicularidade do spindle (tramming)

1. Desligue o spindle da energia.
2. Prenda o relógio em uma haste no spindle e gire à mão sobre a mesa.
3. Compare esquerda com direita e frente com fundo.
4. Corrija com ajuste do suporte ou calços.

## 6. Aplainar a mesa de sacrifício

Faça isso **depois do primeiro corte de teste** da etapa 10, com fresa de faceamento e passes rasos. Faça por trechos, conferindo a altura em vários pontos dos 6 m. Refaça após qualquer ajuste no pórtico ou no spindle.

## Registro

| Medida | X | Y | Z |
|---|---|---|---|
| Passos/mm final | | | |
| Folga (mm) | | | |
| Repetibilidade (mm) | | | |

## Só avance quando

- [ ] A tabela estiver preenchida
- [ ] As diagonais estiverem iguais dentro da medição
- [ ] A configuração atualizada estiver salva

---

[← Etapa 7: Controle com DDCS V3.1](07-controle.md) · [Início](../README.md) · [Etapa 9: Spindle e fresas →](09-spindle-e-fresas.md)

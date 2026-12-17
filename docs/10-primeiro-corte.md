# Etapa 10: Do desenho ao primeiro corte

**Objetivo:** chegar a uma letra cortada em ACM, aumentando o risco aos poucos.

## 1. Teste no ar

1. Copie os testes para o pendrive. Na DDCS, carregue [`01-movimento-no-ar.nc`](../gcode/testes/01-movimento-no-ar.nc) e confira o caminho na tela.
2. **Sem fresa e com o spindle desligado**, defina o zero com pelo menos 30 mm livres abaixo e 110 mm livres em X+ e Y+.
3. Execute com a mão no botão de emergência.

## 2. Quadrado em MDF

1. Prenda um MDF de pelo menos 140 × 140 mm e 6 mm de espessura.
2. Instale a fresa reta de 6 mm.
3. Defina X0 Y0 a 20 mm do canto inferior esquerdo e Z0 no topo.
4. Execute [`02-quadrado-100mm.nc`](../gcode/testes/02-quadrado-100mm.nc). O programa espera 10 s para o spindle chegar a 16.000 rpm. Se não chegar, pare.

Meça o lado externo e o interno do sulco:

```
medida do percurso = (externa + interna) ÷ 2
```

O esperado é 100 mm. Compare X com Y e as duas diagonais.

## 3. Linhas de teste em ACM

1. Retire todo o pó de MDF.
2. Prenda um retalho de ACM de pelo menos 100 × 100 mm, apoiado por inteiro.
3. Instale a fresa de 3 mm e 1 corte.
4. Defina X0 Y0 a 20 mm do canto inferior esquerdo e Z0 no topo.
5. Execute [`03-linhas-acm.nc`](../gcode/testes/03-linhas-acm.nc): quatro sulcos de 1 mm, a 600, 800, 1.000 e 1.200 mm/min.
6. Escolha o avanço com menos rebarba e sem plástico derretido.

## 4. Sua primeira letra

1. **CAD:** desenhe uma letra simples, de uns 100 mm. Converta o texto em contorno fechado.
2. **DXF:** exporte em milímetros e confira a medida ao abrir no CAM.
3. **CAM:** use compensação **externa** no contorno e **interna** nos vazios, como o miolo do "A".
4. Corte primeiro os vazios e depois o contorno.
5. Adicione **pontes (tabs)** para a letra e o miolo não se soltarem.
6. Escolha o pós-processador compatível com a DDCS, em milímetros, e simule. Sem um próprio, teste um pós-processador genérico ou de Mach3 e confira o arquivo com os [cuidados de G-code](07-controle.md).
7. Faça um ensaio com o Z zerado mais alto e o spindle desligado.
8. Refaça o zero do Z e corte.
9. Com tudo parado, solte as pontes e remova a rebarba.

## Fixação da chapa

- Antes de usar uma chapa inteira, corte peças pequenas em retalho nas **duas pontas e no centro** da mesa.
- Prenda perto das bordas e mantenha os grampos fora do caminho.
- Fita dupla face ou vácuo ajudam em peças pequenas.
- Mantenha o filme protetor até o fim, se não enroscar na fresa.

## Programas úteis

| Função | Opções |
|---|---|
| CAD | FreeCAD, SketchUp, Inkscape |
| CAM | FreeCAD CAM, Fusion, Vectric |
| Controle | DDCS V3.1, com o arquivo no pendrive |

## Se algo der errado

Para pausar, use a tecla de pausa da DDCS. **Em perigo, use o botão de emergência.** Depois, refaça a referência e confira o zero.

## Só avance quando

- [ ] O quadrado estiver medido e registrado
- [ ] O avanço para ACM estiver escolhido
- [ ] A primeira letra estiver pronta
- [ ] DXF, G-code e parâmetros estiverem guardados

---

[← Etapa 9: Spindle e fresas](09-spindle-e-fresas.md) · [Início](../README.md) · [Etapa 11: Manutenção e problemas →](11-manutencao.md)

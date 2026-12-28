# Base e pórtico: desenho v01

Primeiro desenho da estrutura, de 2026-12-17. As medidas abaixo foram lidas no arquivo do AutoCAD.

📐 **[Baixar o DWG](conjunto-base-portico-v01.dwg)** (AutoCAD 2013 ou mais novo) · Crédito do desenho: Clenilso Felipe

![Vista lateral e vista de cima da base e do pórtico, com as cotas de 6100, 2200, 700 e 1164,74 mm](conjunto-base-portico-v01.png)

> ⚠️ **Não corte nem solde por esta versão.** Veja antes as [correções](#o-que-corrigir-antes-de-cortar). A estrutura ainda precisa da validação do engenheiro.

> 🧊 A v02 está sendo feita no [modelo 3D em build123d](build123d/), com as correções já aplicadas.

## Medidas do desenho

| Medida | Valor |
|---|---|
| Base | 6100 × 2200 mm |
| Altura da base | 700 mm, sem pés niveladores |
| Altura até o topo da placa do Z | 1164,74 mm, sem o motor do Z |
| Largura com os motores do Y | **2340 mm**: cada suporte sai 70 mm para o lado |
| Travessas internas de cima | 2, deixando vãos de cerca de 1,87 a 1,92 m |
| Travessas internas de baixo | Existem, mas ainda não foram desenhadas |
| Pés | 4 por lado, de 500 mm, entre o quadro de cima e o de baixo |
| Ponte | 1 tubo de 100 × 100 mm, sobre laterais de 150 mm |
| Vão livre sob a ponte | 186 mm acima da base |
| Chapa de cada lado do pórtico | 300 × 170 × 10 mm, com 2 patins |
| Placa do Z | 300 mm de altura × 10 mm |

## O que já está certo

- ✅ Base de 6,10 × 2,20 m, com longarinas de 5,90 m e fechamentos nas pontas.
- ✅ Furação dos patins de 40 × 53 mm, igual à do HGW-20CC.
- ✅ Suporte do motor com rasgos, para regular o encaixe do pinhão.
- ✅ Pórtico baixo, que balança menos que os 1,50 m previstos antes.
- ✅ Posição do motor do Y, **se a cremalheira ficar em cima da longarina**, encostada na borda e com os dentes para fora:

```
linha de contato da cremalheira = 17 − 15,5 = 1,5 mm para dentro da borda
centro do pinhão = 19,0 − 1,5 = 17,5 mm para fora    (no desenho: 17,8 mm)
```

Nessa posição, o pinhão não pode descer abaixo do topo da longarina, ou raspa nela.

## O que corrigir antes de cortar

**As 6 correções foram aprovadas em 2026-12-17** e entram na versão v02.

| Nº | Problema | Correção aprovada |
|---|---|---|
| 1 | **A mesa não tem apoio.** Em um vão de 1,87 m, um MDF de 18 mm cede cerca de 14 mm só com o próprio peso | Um apoio a cada **0,5 m**: mais 9 travessas, por exemplo de 100 × 50 mm em pé |
| 2 | **A ponte tem um tubo só.** Ela cede cerca de 0,23 mm, mais que o erro de 0,2 mm | **Dois tubos, um sobre o outro:** 0,05 mm. Sobra altura para isso |
| 3 | **Pés muito distantes.** Com o pórtico no meio do vão, a longarina cede até 0,16 mm | Mais 3 pés por lado, um no meio de cada vão: 0,02 mm |
| 4 | **A guia do Y está 50 mm deslocada.** Uma ponta fica sem apoio, por causa do canto chanfrado | Centralizar: começar e terminar a **50 mm** de cada ponta da base |
| 5 | **O patim está menor que o real:** 59 mm de comprimento e 26,2 mm de altura | HGW-20CC: cerca de **77,5 mm** de comprimento e **30 mm** de altura com a guia. Medir a peça |
| 6 | **As guias do X estão na borda do tubo**, perto do canto arredondado | Afastar cerca de 10 mm da borda. Com dois tubos, deixar uma em cada tubo |

As flexões são estimativas simples e **não incluem torção**.

### Falta desenhar

- [ ] Travessas do quadro de baixo
- [ ] Cremalheiras do Y e do X
- [ ] Barra chata sob as guias, para a rosca
- [ ] Mesa e apoios
- [ ] Conjunto do Z: fuso, guias, [motor com freio](../../maquina/eixo-z.md) e spindle
- [ ] Motor do X
- [ ] Pés niveladores: eles aumentam a altura da mesa
- [ ] Sensores, batentes, esteiras e proteções
- [ ] Vista de frente

## Quantidade de metalon

Barras de 6 m, com 3 mm por corte, já com as correções aprovadas:

| Peça | Corte | Quantidade |
|---|---|---|
| Longarinas, em cima e embaixo | 5,90 m | 4 |
| Fechamentos, em cima e embaixo | 2,20 m | 4 |
| Travessas internas de cima | 2,00 m | 2 |
| Travessas internas de baixo, quantidade a confirmar | 2,00 m | 2 |
| Pés | 0,50 m | 14 |
| Ponte | 2,20 m | 2 |
| Laterais do pórtico | 0,15 m | 2 |
| **Total** | | **52,1 m: 9 barras** |

Há 6 barras: **faltam 3.** Os apoios da mesa usam outro tubo: 9 × 2,00 m, ou 3 barras.

### Plano de corte

| Barra | Cortes | Sobra |
|---|---|---|
| 1 a 4 | 5,90 | 0,10 m cada |
| 5 a 7 | 2,20 + 2,20 + 3 × 0,50 | 0,08 m cada |
| 8 | 2,00 + 2,00 + 3 × 0,50 + 2 × 0,15 | 0,18 m |
| 9 | 2,00 + 2,00 + 2 × 0,50 | 0,99 m |

A barra 9 ainda comporta mais um pé. Com mais de 2 travessas embaixo, será preciso outra barra.

---

[← CAD](README.md) · [Etapa 2: Projeto e decisões](../../docs/02-projeto.md) · [Etapa 4: Estrutura mecânica](../../docs/04-estrutura.md)

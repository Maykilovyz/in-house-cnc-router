# CNC feita em casa para corte de ACM

Documentação da construção, do zero, de uma CNC para cortar chapas de ACM (alumínio composto) usadas em letreiros, logomarcas e fachadas.

O ponto de partida foi um TCC da UNAMA; medidas, peças e cálculos são próprios desta máquina. Veja os [créditos](#créditos).

> **Status:** 🔧 em produção. Os materiais já foram adquiridos. As principais decisões já foram tomadas; **faltam as pendências abaixo**. Os valores calculados são provisórios. O que for decidido e montado de verdade fica registrado no [diário de construção](diario/README.md).

## As quatro partes da máquina

| Parte | Conteúdo |
|---|---|
| ⚙️ [1. Mecânica](maquina/1-mecanica.md) | Estrutura, guias lineares, patins, cremalheira helicoidal com pinhão e fusos |
| ⚡ [2. Elétrica](maquina/2-eletrica.md) | Quadro elétrico, inversor de frequência e spindle Tecmaf de 3 CV |
| 🤖 [3. Mecatrônica](maquina/3-mecatronica.md) | Motores de passo, drivers digitais, sensores e DDCS V3.1 |
| 🛡️ [4. Adequação à NR-12](maquina/4-nr12.md) | Requisitos de segurança, item por item |

## ⚠️ Pendências antes de montar e ligar

| Pendência | O que fazer |
|---|---|
| O cabo de emergência **não substitui** grade ou cortina de luz | Definir com o engenheiro: [parte 4](maquina/4-nr12.md#cabo-de-emergência) |
| O Z pode descer sem energia | Redutor não é freio; sugestão na [etapa 2](docs/02-projeto.md#5-eixo-z-fuso) |
| O redutor de 10:1 dá ao Z força acima do limite do fuso | Corrente em 70% e limites testados, ou trocar por 4:1: [etapa 2](docs/02-projeto.md#5-eixo-z-fuso) |
| O Z não tem encoder | Conferir a profundidade a cada chapa: [etapa 2](docs/02-projeto.md#5-eixo-z-fuso) |
| O painel Safety Box suporta 2 CV e o spindle tem 3 CV | Não passar a potência por ele: [parte 4](maquina/4-nr12.md#painel-de-segurança-safety-box) |
| O inversor de 7,3 A foi mantido para o spindle de 7,9 A | Limitar e medir a corrente em corte: [parte 2](maquina/2-eletrica.md) |
| O pinhão pode sobrecarregar o eixo dos motores | Mancal de apoio e aceleração baixa: [etapa 2](docs/02-projeto.md#motores-de-x-e-y) |
| Faltam cremalheira do X, metalon e sensores NPN | [Lista do que comprar](docs/03-materiais.md#o-que-falta-comprar) |

## O caminho

```mermaid
flowchart TD
    A["Básico<br/>entender e planejar"] --> B["Intermediário<br/>montar e ligar"]
    B --> C["Operação<br/>calibrar e cortar"]
    C --> D["Avançado<br/>medir e melhorar"]
```

### 🟢 Básico: entender e planejar

| Etapa | Guia | Ao terminar você terá |
|---|---|---|
| 0 | [Fundamentos](docs/00-fundamentos.md) | Entendido como uma CNC funciona |
| 1 | [Segurança](docs/01-seguranca.md) | Regras e equipamentos definidos |
| 2 | [Projeto e decisões](docs/02-projeto.md) | Tamanho, materiais e componentes escolhidos |
| 3 | [Lista de materiais](docs/03-materiais.md) | Peças e ferramentas para comprar |

### 🟡 Intermediário: montar e ligar

| Etapa | Guia | Ao terminar você terá |
|---|---|---|
| 4 | [Estrutura mecânica](docs/04-estrutura.md) | Base, pórtico e eixo Z no esquadro |
| 5 | [Sistema de movimento](docs/05-movimento.md) | Eixos deslizando livres à mão |
| 6 | [Elétrica e ligações](docs/06-eletronica.md) | Painel ligado e testado por partes |
| 7 | [Controle com DDCS V3.1](docs/07-controle.md) | Máquina obedecendo à controladora |

### 🟠 Operação: calibrar e cortar

| Etapa | Guia | Ao terminar você terá |
|---|---|---|
| 8 | [Calibração](docs/08-calibracao.md) | Medidas confiáveis |
| 9 | [Spindle e fresas](docs/09-spindle-e-fresas.md) | Parâmetros de corte calculados |
| 10 | [Do desenho ao primeiro corte](docs/10-primeiro-corte.md) | Primeira peça pronta |
| 11 | [Manutenção e problemas](docs/11-manutencao.md) | Rotina de cuidados e diagnóstico |

### 🔴 Avançado: medir e melhorar

| Etapa | Guia | Ao terminar você terá |
|---|---|---|
| 12 | [Melhorias avançadas](docs/12-avancado.md) | Um plano de evolução da máquina |

Ficou em dúvida com algum termo? Veja o [glossário](docs/glossario.md).

## A máquina

| Item | Escolha |
|---|---|
| **Medidas externas** | **2,20 m de frente × 6,10 m de comprimento**; mesa a 0,70 m e topo do pórtico a 1,50 m |
| Área útil estimada | 1650 × 5600 mm, a confirmar no CAD |
| Material | Chapas de ACM de 1,5 × 5 m, com 5 mm; corte e vinco |
| Erro aceitável | 0,2 mm |
| Tipo | Pórtico móvel, mesa fixa |
| Estrutura | Metalon galvanizado 100 × 100 × 3 mm, soldado |
| Guias | HGR20, com patins de aba HGW-20CC |
| X e Y | Cremalheira helicoidal módulo 1,5 Q8 e pinhão de 24 dentes (120 mm por volta) |
| Z | Fuso de esferas 1605 de 300 mm, com mancais BK12 e BF12 |
| Motores | X (1) e Y (2): NEMA 34 de 12 N·m com encoder, sem redutor. Z (1): NEMA 23 de 2,0 N·m, sem encoder, com redutor 10:1 |
| Drivers | 3 Tecmaf TMA.DES.HSS86 no X e no Y; 1 Applied Motion STR8 no Z |
| Fonte dos drivers | 48 VCC, 25 A |
| Sensores | 6 indutivos NPN NF, dois por eixo |
| Controle | DDCS V3.1 de 4 eixos; arquivos do Aspire 12 |
| Ferramenta | Spindle Tecmaf de 3 CV, 18.000 rpm, ER20 |
| Inversor | WEG CFW500, 7,3 A |
| Rede | 220 V trifásica |
| Segurança | Painel Safety Box, com relé de segurança |

Os cálculos estão na [etapa 2](docs/02-projeto.md).

## Progresso da construção

- [ ] 0. Fundamentos estudados
- [ ] 1. Plano de segurança pronto
- [ ] 2. Projeto definido
- [x] 3. Materiais comprados
- [ ] 4. Estrutura montada
- [ ] 5. Movimento instalado
- [ ] 6. Quadro e ligações prontos
- [ ] 7. DDCS configurada
- [ ] 8. Máquina calibrada
- [ ] 9. Spindle pronto
- [ ] 10. Primeiro corte feito
- [ ] 11. Rotina de manutenção em uso
- [ ] 12. Primeira melhoria avançada
- [ ] Adequação à NR-12 concluída

## Organização do repositório

| Pasta | Conteúdo |
|---|---|
| [`maquina/`](maquina/README.md) | As quatro partes: o que a máquina tem |
| [`docs/`](docs/00-fundamentos.md) | Guias passo a passo |
| [`diario/`](diario/README.md) | Registro do que foi feito, com fotos e erros |
| [`hardware/`](hardware/README.md) | Lista de materiais, CAD e esquemas elétricos |
| [`controle/`](controle/README.md) | Parâmetros da DDCS |
| [`gcode/`](gcode/README.md) | Programas de teste |
| [`imagens/`](imagens/README.md) | Fotos e figuras |

## ⚠️ Aviso

Uma CNC tem tensão de rede, partes que esmagam e uma ferramenta em alta rotação. Leia a [etapa de segurança](docs/01-seguranca.md) antes de comprar ou ligar qualquer coisa. A parte ligada à rede elétrica deve ser feita ou revisada por um profissional qualificado.

## Créditos

Ponto de partida: SILVA, Clenilso Aldir Felipe da. *Desenvolvimento de uma máquina CNC para corte de chapas de ACM*. Trabalho de Conclusão de Curso (Engenharia Mecânica), UNAMA, Belém, 2025.

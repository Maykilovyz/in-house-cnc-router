# CNC feita em casa para corte de ACM

Documentação da construção, do zero, de uma CNC para cortar chapas de ACM (alumínio composto) usadas em letreiros, logomarcas e fachadas.

O ponto de partida foi um TCC da UNAMA; medidas, peças e cálculos são próprios desta máquina. Veja os [créditos](#créditos).

> **Status:** 🔧 em produção. Os materiais já foram adquiridos. As especificações abaixo são uma **proposta provisória** e serão trocadas pelas peças reais conforme a construção avança. O que for decidido e montado de verdade fica registrado no [diário de construção](diario/README.md).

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
| 6 | [Eletrônica](docs/06-eletronica.md) | Painel ligado e testado por partes |
| 7 | [Controle com LinuxCNC](docs/07-controle.md) | Máquina obedecendo ao computador |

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
| **Medidas externas** | **2,20 m de frente × 6,10 m de comprimento × 0,70 m de altura** |
| Área útil estimada | 1650 × 5600 mm, a confirmar no CAD |
| Material | Chapas de ACM |
| Tipo | Pórtico móvel, mesa fixa |
| Estrutura | Tubos de aço carbono |
| Guias | Trilhos perfilados de 20 mm |
| X e Y | Cremalheira módulo 1,5 com redução 5:1 |
| Z | Fuso de esferas 1605 |
| Motores | 4 de passo em malha fechada, 4 N·m, um deles com freio para o Z |
| Controle | LinuxCNC com placa Mesa 7i96S, por Ethernet |
| Ferramenta | Spindle de 2,2 kW, refrigerado a ar, com inversor |

Os motivos e as alternativas estão na [etapa 2](docs/02-projeto.md).

## Progresso da construção

- [ ] 0. Fundamentos estudados
- [ ] 1. Plano de segurança pronto
- [ ] 2. Projeto definido
- [x] 3. Materiais comprados
- [ ] 4. Estrutura montada
- [ ] 5. Movimento instalado
- [ ] 6. Eletrônica ligada
- [ ] 7. LinuxCNC configurado
- [ ] 8. Máquina calibrada
- [ ] 9. Spindle pronto
- [ ] 10. Primeiro corte feito
- [ ] 11. Rotina de manutenção em uso
- [ ] 12. Primeira melhoria avançada

## Organização do repositório

| Pasta | Conteúdo |
|---|---|
| [`docs/`](docs/00-fundamentos.md) | Guias passo a passo |
| [`diario/`](diario/README.md) | Registro do que foi feito, com fotos e erros |
| [`hardware/`](hardware/README.md) | Lista de materiais, CAD e esquemas elétricos |
| [`controle/`](controle/README.md) | Configurações do LinuxCNC |
| [`gcode/`](gcode/README.md) | Programas de teste |
| [`imagens/`](imagens/README.md) | Fotos e figuras |

## ⚠️ Aviso

Uma CNC tem tensão de rede, partes que esmagam e uma ferramenta em alta rotação. Leia a [etapa de segurança](docs/01-seguranca.md) antes de comprar ou ligar qualquer coisa. A parte ligada à rede elétrica deve ser feita ou revisada por um profissional qualificado.

## Créditos

Ponto de partida: SILVA, Clenilso Aldir Felipe da. *Desenvolvimento de uma máquina CNC para corte de chapas de ACM*. Trabalho de Conclusão de Curso (Engenharia Mecânica), UNAMA, Belém, 2025.

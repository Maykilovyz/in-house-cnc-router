<p align="center">
  <img src="imagens/capa.svg" alt="Desenho animado da CNC: o pórtico anda sobre uma mesa de 6,10 por 2,20 metros e corta as letras A, C e M em uma chapa" width="100%">
</p>

<h1 align="center">CNC de 6 metros feita em casa</h1>

<p align="center">
  Uma máquina para cortar e vincar chapas inteiras de ACM, construída do zero.<br>
  Aqui ficam o projeto, as contas, as peças e também os erros.
</p>

<p align="center">
  <a href="#em-que-pé-está"><img src="https://img.shields.io/badge/fase-projeto_e_compras-ff5a36" alt="Fase atual: projeto e compras"></a>
  <a href="https://github.com/Maykilovyz/in-house-cnc-router/stargazers"><img src="https://img.shields.io/github/stars/Maykilovyz/in-house-cnc-router?label=estrelas&color=0e2a33" alt="Número de estrelas"></a>
</p>

<p align="center">
  <a href="#em-que-pé-está">Andamento</a> ·
  <a href="#o-que-ainda-falta-comprar">Compras</a> ·
  <a href="#o-que-o-projeto-já-ensinou">Aprendizados</a> ·
  <a href="#a-máquina">A máquina</a> ·
  <a href="#guias-passo-a-passo">Guias</a> ·
  <a href="diario/README.md">Diário</a> ·
  <a href="#acompanhe-e-participe">Acompanhe</a>
</p>

## O projeto

ACM é a chapa de alumínio composto usada em letreiros, logomarcas e fachadas. Esta CNC está sendo feita para receber uma chapa de **1,5 × 5 m** inteira, recortar as peças e abrir os vincos de dobra.

| 6,10 × 2,20 m | 0,2 mm | 3 CV | 18.000 rpm |
|:---:|:---:|:---:|:---:|
| tamanho da máquina | erro que buscamos | motor de corte | rotação máxima |

**Nada aqui é projeto pronto.** A máquina ainda não foi montada, os cálculos são provisórios e cada decisão é registrada quando acontece.

## Em que pé está

| Fase | Progresso | Agora |
|---|---|---|
| 📐 Projeto | 🟩🟩🟩🟩🟩🟩🟩⬜⬜⬜ 70% | Desenho v01 revisado; falta a v02 |
| 🛒 Compras | 🟩🟩🟩🟩🟩🟩⬜⬜⬜⬜ 60% | 6 de 10 itens comprados; [o que falta](#o-que-ainda-falta-comprar) |
| 🔥 Estrutura | ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ 0% | Espera a v02 |
| ⚙️ Movimento | ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ 0% | Guias, cremalheiras e fuso |
| ⚡ Elétrica | ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ 0% | Quadro e ligações |
| 🎯 Calibração | ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ 0% | Ajustes e testes |
| ✂️ **Primeiro corte** | ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ 0% | A meta |
| 🛡️ NR-12 | 🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ 30% | Proteções definidas pelo engenheiro; falta instalar |

**Próximo passo:** conferir a v02 no [modelo 3D em build123d](hardware/cad/build123d/), que já tem as [6 correções aprovadas](hardware/cad/base-e-portico.md#o-que-corrigir-antes-de-cortar).

### O que ainda falta comprar

| | Item |
|---|---|
| ⬜ | Motor do Z com freio |
| ⬜ | Fusível, 2 relés e 1 temporizador do Z |
| ⬜ | Cabo de emergência |
| ⬜ | Barra chata para guias e cremalheiras |

✅ Já chegou: cremalheira do X, 3 barras de metalon, tubos da mesa, 6 sensores NPN, acoplamento e suporte do Z.

<p align="center">
  <a href="hardware/cad/build123d/README.md"><img src="hardware/cad/build123d/vista-3d.png" alt="Modelo 3D da máquina completa, proposta v02" width="640"></a><br>
  <sub>Proposta v02 em 3D, feita com build123d</sub><br><br>
  <a href="hardware/cad/base-e-portico.md"><img src="hardware/cad/conjunto-base-portico-v01.png" alt="Desenho técnico da base e do pórtico, visto de lado e de cima" width="640"></a><br>
  <sub>Desenho v01 da base e do pórtico, de 17/12/2026 · <a href="hardware/cad/conjunto-base-portico-v01.dwg">baixar o DWG</a></sub>
</p>

<details>
<summary><strong>Ver as pendências técnicas antes de montar e ligar</strong></summary>

<br>

| Pendência | O que fazer |
|---|---|
| O cabo de emergência **não substitui** grade ou cortina de luz | Proteções já definidas pelo engenheiro; registrar quais são: [parte 4](maquina/4-nr12.md#cabo-de-emergência) |
| O Z pode descer sem energia | Comprar o motor com freio e seguir [Eixo Z pronto para montar](maquina/eixo-z.md) |
| O Z não tem encoder | Conferir a profundidade a cada chapa |
| O painel Safety Box suporta 2 CV e o spindle tem 3 CV | Não passar a potência por ele: [parte 4](maquina/4-nr12.md#painel-de-segurança-safety-box) |
| O inversor de 7,3 A foi mantido para o spindle de 7,9 A | Limitar e medir a corrente em corte: [parte 2](maquina/2-eletrica.md) |
| O pinhão pode sobrecarregar o eixo dos motores | Mancal de apoio e aceleração baixa: [etapa 2](docs/02-projeto.md#motores-de-x-e-y) |
| O desenho da base precisa de correções | Incluir na v02 as [seis correções aprovadas](hardware/cad/base-e-portico.md#o-que-corrigir-antes-de-cortar) antes de cortar |
| Faltam motor do Z, peças do freio, cabo de emergência e barra chata | [Lista do que comprar](docs/03-materiais.md#o-que-falta-comprar) |

</details>

## O que o projeto já ensinou

Antes da primeira solda, as contas já mudaram a máquina:

- **Um tubo não basta na ponte.** Com um só tubo, ela cederia 0,23 mm, mais que o erro permitido. Com dois, um sobre o outro, cai para 0,05 mm. [Ver a conta](docs/02-projeto.md#travessa-do-pórtico)
- **Mais força pode quebrar a máquina.** O redutor de 10:1 daria ao eixo Z mais que o dobro da força indicada para o fuso. Saiu do projeto. [Ver a conta](docs/02-projeto.md#5-eixo-z-fuso)
- **Sensor parecido não serve.** Os sensores comprados eram PNP, e a controladora precisa de NPN. Ligados direto, não funcionariam. [Ver o motivo](maquina/3-mecatronica.md#sensores-de-fim-de-curso)
- **O calor estica a chapa.** Com 10 °C a mais, uma chapa de 5 m cresce 1,1 mm, cinco vezes o erro que buscamos. [Ver a conta](docs/02-projeto.md#base)
- **Erro também é registro.** Um ajuste publicado aqui nem seria aceito pela controladora. A correção está no [diário](diario/2026-12-16-eixo-z-final.md).

## A máquina

```mermaid
flowchart LR
    A["Desenho<br/>no Aspire"] --> B["Controladora<br/>DDCS V3.1"]
    B --> C["Drivers"]
    C --> D["Motores<br/>X, Y e Z"]
    D --> E["Corte<br/>no ACM"]
    B --> F["Inversor"]
    F --> G["Spindle"]
    G --> E
```

| Parte | O que você encontra |
|---|---|
| ⚙️ [Mecânica](maquina/1-mecanica.md) | Estrutura de metalon, guias, cremalheiras e fuso |
| ⚡ [Elétrica](maquina/2-eletrica.md) | Quadro, inversor WEG e spindle de 3 CV |
| 🤖 [Mecatrônica](maquina/3-mecatronica.md) | Motores, drivers, sensores e controladora |
| 🛡️ [Segurança NR-12](maquina/4-nr12.md) | Os requisitos da norma, item por item |
| 🔩 [Eixo Z](maquina/eixo-z.md) | Um eixo completo: peças, ligação, parâmetros e testes |
| 🔄 [Mapa de fluxo de valor](docs/mapa-fluxo-valor.md) | Do pedido à entrega: onde o trabalho agrega valor e onde espera |

<details>
<summary><strong>Ver a ficha técnica completa</strong></summary>

<br>

| Item | Escolha |
|---|---|
| **Medidas externas** | **2,20 m de frente × 6,10 m de comprimento**; base com 0,70 m de altura e topo da placa do Z a 1,16 m, no desenho v01 |
| Área útil estimada | 1650 × 5600 mm, a confirmar no CAD |
| Material | Chapas de ACM de 1,5 × 5 m, com 5 mm; corte e vinco |
| Erro aceitável | 0,2 mm |
| Tipo | Pórtico móvel, mesa fixa |
| Estrutura | Metalon galvanizado 100 × 100 × 3 mm, soldado |
| Guias | HGR20, com patins de aba HGW-20CC |
| X e Y | Cremalheira helicoidal módulo 1,5 Q8 e pinhão de 24 dentes (120 mm por volta) |
| Z | Fuso de esferas 1605 de 300 mm, com mancais BK12 e BF12 |
| Motores | X (1) e Y (2): NEMA 34 de 12 N·m com encoder, sem redutor. Z (1): NEMA 23 de 1,9 N·m com freio, sem redutor |
| Drivers | 3 Tecmaf TMA.DES.HSS86 no X e no Y; 1 Applied Motion STR8 no Z |
| Fonte dos drivers | 48 VCC, 25 A |
| Sensores | 6 indutivos NPN NF, dois por eixo |
| Controle | DDCS V3.1 de 4 eixos; arquivos do Aspire 12 |
| Ferramenta | Spindle Tecmaf de 3 CV, 18.000 rpm, ER20 |
| Inversor | WEG CFW500, 7,3 A |
| Rede | 220 V trifásica |
| Segurança | Painel Safety Box, com relé de segurança |

Os cálculos estão na [etapa 2](docs/02-projeto.md) e as peças, na [lista de materiais](hardware/lista-de-materiais.csv).

</details>

## Guias passo a passo

São 13 etapas, do primeiro conceito às melhorias. **Nunca viu uma CNC por dentro?** Comece pelos [fundamentos](docs/00-fundamentos.md) e deixe o [glossário](docs/glossario.md) aberto ao lado.

| Fase | Guias |
|---|---|
| 🟢 **Entender e planejar** | 0. [Fundamentos](docs/00-fundamentos.md)<br>1. [Segurança](docs/01-seguranca.md)<br>2. [Projeto e decisões](docs/02-projeto.md)<br>3. [Lista de materiais](docs/03-materiais.md) |
| 🟡 **Montar e ligar** | 4. [Estrutura mecânica](docs/04-estrutura.md)<br>5. [Sistema de movimento](docs/05-movimento.md)<br>6. [Elétrica e ligações](docs/06-eletronica.md)<br>7. [Controle com DDCS V3.1](docs/07-controle.md) |
| 🟠 **Calibrar e cortar** | 8. [Calibração](docs/08-calibracao.md)<br>9. [Spindle e fresas](docs/09-spindle-e-fresas.md)<br>10. [Do desenho ao primeiro corte](docs/10-primeiro-corte.md)<br>11. [Manutenção e problemas](docs/11-manutencao.md) |
| 🔴 **Medir e melhorar** | 12. [Melhorias avançadas](docs/12-avancado.md) |

## Acompanhe e participe

- **Para receber as novidades:** clique em **Watch**, no topo da página.
- **Para apoiar:** deixe uma ⭐. Ajuda outras pessoas a encontrar o projeto.
- **Achou um erro ou já fez algo parecido?** [Abra uma issue](https://github.com/Maykilovyz/in-house-cnc-router/issues/new). Correções são muito bem-vindas.
- **Quer ver os bastidores?** O [diário de construção](diario/README.md) mostra cada decisão, com os problemas encontrados.

<details>
<summary><strong>Ver como o repositório está organizado</strong></summary>

<br>

| Pasta | Conteúdo |
|---|---|
| [`maquina/`](maquina/README.md) | As quatro partes: o que a máquina tem |
| [`docs/`](docs/00-fundamentos.md) | Guias passo a passo |
| [`diario/`](diario/README.md) | Registro do que foi feito, com fotos e erros |
| [`hardware/`](hardware/README.md) | Lista de materiais, CAD e esquemas elétricos |
| [`controle/`](controle/README.md) | Parâmetros da DDCS |
| [`gcode/`](gcode/README.md) | Programas de teste |
| [`imagens/`](imagens/README.md) | Fotos e figuras |

</details>

## ⚠️ Antes de copiar esta máquina

Uma CNC tem tensão de rede, partes que esmagam e uma ferramenta em alta rotação. Os valores daqui **ainda não foram testados em uma máquina real**. Leia a [etapa de segurança](docs/01-seguranca.md) antes de comprar ou ligar qualquer coisa. A parte elétrica deve ser feita ou revisada por um profissional qualificado.

## Créditos

O ponto de partida foi este TCC; medidas, peças e cálculos são próprios desta máquina.

> SILVA, Clenilso Aldir Felipe da. *Desenvolvimento de uma máquina CNC para corte de chapas de ACM*. Trabalho de Conclusão de Curso (Engenharia Mecânica), UNAMA, Belém, 2025.

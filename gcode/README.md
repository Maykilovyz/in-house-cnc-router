# G-code de teste

Confira sempre o caminho na tela da DDCS antes de executar. Os arquivos ainda não foram testados em uma máquina real.

| Arquivo | O que faz | Espaço necessário |
|---|---|---|
| [`00-eixo-z.nc`](testes/00-eixo-z.nc) | Sobe e desce o Z dez vezes, para achar perda de passos | Z: 60 mm livres acima e 10 mm abaixo do zero |
| [`01-movimento-no-ar.nc`](testes/01-movimento-no-ar.nc) | Move os três eixos, sem fresa e sem ligar a ferramenta | X e Y: 0 a 100 mm; Z: 0 a 10 mm |
| [`02-quadrado-100mm.nc`](testes/02-quadrado-100mm.nc) | Faz um sulco quadrado de 1 mm | X e Y: 0 a 100 mm; Z: −1 a 10 mm |
| [`03-linhas-acm.nc`](testes/03-linhas-acm.nc) | Faz quatro sulcos em ACM, com avanços diferentes | X: 0 a 60 mm; Y: 0 a 45 mm; Z: −1 a 10 mm |

Os testes 02 e 03 esperam 10 s após ligar o spindle. Na DDCS, `G4 P` é em milissegundos; em outros controles, 10000 pode significar segundos.

As instruções estão na [etapa 10](../docs/10-primeiro-corte.md).

[← Voltar ao início](../README.md)

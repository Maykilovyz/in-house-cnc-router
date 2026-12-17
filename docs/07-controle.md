# Etapa 7: Controle com LinuxCNC

**Objetivo:** mover cada eixo com segurança pelo LinuxCNC e pela placa Mesa 7i96S. Mantenha o spindle desligado e sem fresa.

> Use a documentação da versão instalada: [LinuxCNC](https://linuxcnc.org/docs/) e [manual da 7i96S](http://www.mesanet.com/pdf/parallel/7i96sman.pdf).

## 1. Instalar

1. Instale a imagem oficial do LinuxCNC em um computador dedicado.
2. Rode o teste de latência por bastante tempo, usando o computador normalmente.
3. Desative suspensão e economia de energia.
4. Configure a porta Ethernet na mesma rede da placa, conforme o manual, e teste a resposta.
5. Abra o LinuxCNC em uma **simulação** e aprenda a interface antes de ligar a máquina.

## 2. Criar a configuração

Comece por uma configuração gerada para a 7i96S. Depois, ajuste-a para quatro *joints*: X, dois Y e Z.

O trecho [`controle/exemplo-portico.ini`](../controle/exemplo-portico.ini) mostra as partes próprias do pórtico. **Ele não é uma configuração completa.**

| Eixo | Escala | Velocidade inicial | Aceleração inicial |
|---|---|---|---|
| X | 84,883 passos/mm | 16 mm/s | 50 mm/s² |
| Y, dois lados | 84,883 passos/mm | 16 mm/s | 50 mm/s² |
| Z | 320 passos/mm | 5 mm/s | 30 mm/s² |

No arquivo, use ponto decimal e velocidades em **mm por segundo**. Os dois lados do Y precisam ter valores idênticos, exceto o sinal da escala, se for preciso inverter um motor.

## 3. Testar o movimento

1. **Deixe os pinhões do Y desengatados.** Motores em sentidos opostos torcem o pórtico.
2. Ligue a máquina e mova cada eixo 1 mm, devagar.
3. Confira: X+ direita, Y+ fundo, Z+ para cima.
4. Se precisar inverter, troque o sinal da escala.
5. Marque os dois pinhões e confirme que ambos moveriam o pórtico no **mesmo sentido** e na mesma distância.
6. Desligue, engate os pinhões e confira o esquadro.

## 4. Emergência e alarmes

1. Acione cada sensor à mão e observe a entrada na tela.
2. Acione cada botão de emergência: a energia dos motores deve cair, o freio do Z deve travar e o LinuxCNC deve sair do estado ligado.
3. Simule o alarme de cada driver, um por vez. **Todos os eixos devem parar.**

## 5. Referência da máquina

1. Teste cada sensor antes de procurar a referência.
2. Faça o Z subir **primeiro**.
3. Referencie os dois lados do Y juntos. Um valor **negativo e igual** em `HOME_SEQUENCE` sincroniza o movimento final.
4. Meça o esquadro e corrija a diferença entre os lados com `HOME_OFFSET`.
5. Repita várias vezes e compare a posição.
6. Configure os limites por software.

## 6. Aumentar a velocidade

Altere uma variável por vez. Observe o erro de posição dos drivers e teste ida e volta com o relógio comparador. Suba devagar até a meta de 10.000 mm/min (cerca de 167 mm/s) em X e Y.

## 7. Integrar o spindle

1. Configure antes o inversor ([etapa 9](09-spindle-e-fresas.md)).
2. Ligue o comando e a saída analógica da placa conforme os dois manuais.
3. Teste `M3`, `M5` e a rotação **sem fresa**.
4. Teste a emergência com o spindle girando sem fresa.

## Só avance quando

- [ ] Os eixos andarem no sentido certo
- [ ] Os dois lados do Y andarem juntos
- [ ] O alarme de um driver parar todos os eixos
- [ ] A referência repetir a posição
- [ ] Emergência, freio e limites funcionarem
- [ ] Os arquivos estiverem salvos em [`controle/`](../controle/README.md)

---

[← Etapa 6: Eletrônica](06-eletronica.md) · [Início](../README.md) · [Etapa 8: Calibração →](08-calibracao.md)

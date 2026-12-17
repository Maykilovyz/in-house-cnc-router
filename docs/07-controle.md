# Etapa 7: Controle com DDCS V3.1

**Objetivo:** configurar a controladora e mover cada eixo com segurança. Mantenha o spindle desligado e sem fresa.

> Siga o [manual da DDCS V3.1](https://download.robokits.co.in/downloads/rmcs_2410_DDCS_v3.1.pdf) e os nomes que aparecem na tela da sua unidade. Os parâmetros podem mudar com o firmware.

## 1. Preparar

1. Confira as duas fontes de 24 VCC.
2. Ligue só a controladora, com os drivers desligados.
3. Anote a versão do firmware, mostrada na tela principal.
4. **Salve os parâmetros originais:** copie o arquivo `setting` da pasta do sistema para um pendrive.

Não atualize o firmware sem necessidade: a atualização pode substituir toda a configuração.

## 2. Ajuste inicial dos eixos

| Eixo | Passos por mm no exemplo | Velocidade inicial | Aceleração inicial |
|---|---|---|---|
| X e Y | 80 | 1000 mm/min | 50 mm/s² |
| Z | 320 | 300 mm/min | 30 mm/s² |

Os **80** valem só para cremalheira módulo 1,5 a 19°31′42″, pinhão de 20 dentes, redução 5:1 e 1600 pulsos por volta. Os **320**, só para fuso de 5 mm por volta. Recalcule na [etapa 2](02-projeto.md) com as suas peças.

Confira na tela a unidade do parâmetro de equivalência de pulsos antes de digitar o valor.

## 3. Entradas

1. Acione cada sensor à mão e veja se a entrada certa muda na tela.
2. Ajuste o nível de acionamento conforme o sensor NF ou NA.
3. Ative os limites físicos **antes** de mover os eixos.
4. Teste a entrada `ESTOP`.

## 4. Testar o movimento

1. **Deixe os pinhões do Y desengatados.** Motores em sentidos opostos torcem o pórtico.
2. Mova cada eixo 1 mm, devagar.
3. Confira: X+ direita, Y+ fundo, Z+ para cima.
4. Marque os dois pinhões do Y e confirme que giram a mesma quantidade e moveriam o pórtico no **mesmo sentido**.
5. Se só um lado estiver invertido, corrija **no driver daquele lado**. Inverter na controladora mudaria os dois.
6. Desligue, alinhe o pórtico nos batentes e engate os pinhões.

## 5. Emergência e alarmes

1. Acione cada botão: a energia de movimento deve cair, o Z deve ficar travado e a DDCS deve indicar a parada.
2. Solte o botão: nada pode se mover ou religar sozinho.
3. Simule o alarme de cada driver. **Os dois lados do Y devem parar.**

## 6. Referência da máquina

1. Referencie o Z **primeiro**, para cima.
2. Depois, X e Y, em baixa velocidade.
3. Repita várias vezes e compare a posição.
4. Configure os limites por software, dentro dos limites físicos.

O homing do Y usa um sensor e move os dois lados juntos. Ele **não corrige o esquadro**: confira os batentes regularmente.

## 7. Spindle

1. Parametrize o inversor pela plaqueta ([etapa 9](09-spindle-e-fresas.md)).
2. Ligue `M3`, `VSO` e `COM-` conforme a [parte 2](../maquina/2-eletrica.md).
3. Ajuste a rotação máxima na DDCS, igual à do inversor.
4. Compare a rotação pedida com a do inversor em três pontos, sem fresa.
5. Confira o parâmetro `#220`: em `1`, o spindle pode ligar ao iniciar o programa **mesmo sem comando no G-code**.

## 8. Cuidados com o G-code da DDCS

| Comando | Atenção |
|---|---|
| `G4 P` | O tempo é em **milissegundos**: `G4 P10000` são 10 s |
| `M0` | Pode subir o Z e mexer no spindle, conforme os parâmetros |
| `G41`, `G42`, `G43` | Compensação **não funciona**, segundo o manual; faça no CAM |
| `G53` | Com defeito, segundo o manual; o equivalente é `G153` |

Se a roda do manípulo continuar movendo a máquina depois de parar, veja o parâmetro `#448`: o valor `1` faz o eixo parar junto.

## 9. Aumentar a velocidade

Altere uma variável por vez. Observe os alarmes dos drivers e teste ida e volta com o relógio comparador.

## Só avance quando

- [ ] Os eixos andarem no sentido certo
- [ ] Os dois lados do Y andarem juntos
- [ ] O alarme de um driver parar os dois lados
- [ ] A referência repetir a posição
- [ ] Emergência, freio e limites funcionarem
- [ ] O arquivo `setting` estiver salvo em [`controle/`](../controle/README.md)

---

[← Etapa 6: Elétrica e ligações](06-eletronica.md) · [Início](../README.md) · [Etapa 8: Calibração →](08-calibracao.md)

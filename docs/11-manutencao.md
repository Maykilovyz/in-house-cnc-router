# Etapa 11: Manutenção e problemas

**Objetivo:** manter a máquina confiável e descobrir falhas com método.

## Rotina

Ajuste os intervalos ao seu uso e aos manuais das peças.

| Quando | O que fazer |
|---|---|
| Todo dia de uso | Limpar guias, cremalheiras e fuso, testar emergência, conferir cabos |
| Todo mês | Reapertar parafusos, verificar pinhões, batentes do Y, emendas e lubrificação |
| A cada três meses | Medir nível da base, folga, esquadro e perpendicularidade |
| Todo ano | Revisar o painel desligado: terminais, poeira e aterramento |

Aspire o pó em vez de soprá-lo para dentro de patins e do painel.

## Diagnóstico

| Sintoma | Verifique primeiro |
|---|---|
| Motor vibra ou entra em alarme | Bobinas ou encoder trocados, aceleração alta |
| Motor esquenta muito | Corrente do driver |
| Peça deslocada no meio do corte | Passos perdidos, pinhão solto ou saltando dente, peça mal presa |
| Medida sempre errada na mesma proporção | Passos por mm |
| Círculos ovais | Folga no pinhão, passos por mm de X e Y |
| Cantos fora de esquadro | Alinhamento do pórtico |
| Erro que se repete a cada volta do pinhão | Pinhão excêntrico ou dente danificado |
| Batida sempre no mesmo ponto | Emenda da guia ou da cremalheira |
| Pórtico trava ou range | Um lado do Y adiantado em relação ao outro |
| Plástico grudado na fresa | Rotação alta, avanço baixo, fresa cega |
| Rebarba no alumínio | Fresa cega, chapa vibrando |
| Driver entra em alarme ao acelerar | Código do alarme, fonte, esforço, aceleração |
| Marcas em degraus na superfície | Perpendicularidade do spindle |
| Alarme falso de fim de curso | Ruído, cabo solto, falta de blindagem |
| DDCS trava ou não responde com o spindle ligado | Interferência: cabo do spindle, blindagem, aterramento, cabo USB |
| Entradas não respondem | Segunda fonte de 24 VCC, sensor PNP ligado sem relé |
| Peças com cerca de 6% de erro | Passos por mm calculados como cremalheira reta |

## Quando a máquina não liga ou para sozinha

1. Leia a mensagem na DDCS e o código ou LED de cada driver.
2. Confira emergência, limites e alarmes.
3. Confira as duas fontes de 24 VCC.
4. Se o `RESET` piscar com aviso sonoro, verifique a entrada `ESTOP` e a emergência do manípulo.
5. Corrija a causa antes de religar. Não desative a entrada para contornar o aviso.

Depois de uma parada brusca, refaça a referência da máquina: a posição mostrada pode estar errada. Se um lado do Y tiver parado antes do outro, confira o esquadro nos batentes.

Registre as manutenções: é também um requisito da [NR-12](../maquina/4-nr12.md).

## Método

1. Anote o que aconteceu e o que mudou por último.
2. Repita no ar, com segurança.
3. Altere **uma coisa por vez**.
4. Registre causa e solução no [diário](../diario/README.md).

## Só avance quando

- [ ] A rotina estiver em uso
- [ ] A máquina fizer vários trabalhos seguidos sem falhas

---

[← Etapa 10: Do desenho ao primeiro corte](10-primeiro-corte.md) · [Início](../README.md) · [Etapa 12: Melhorias avançadas →](12-avancado.md)

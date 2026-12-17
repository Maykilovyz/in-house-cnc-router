# Etapa 11: Manutenção e problemas

**Objetivo:** manter a máquina confiável e descobrir falhas com método.

## Rotina

Ajuste os intervalos ao seu uso e aos manuais das peças.

| Quando | O que fazer |
|---|---|
| Todo dia de uso | Limpar guias, cremalheiras e fuso, testar emergência, conferir cabos |
| Todo mês | Reapertar parafusos, verificar pinhões, emendas e lubrificação |
| A cada três meses | Medir nível da base, folga, esquadro e perpendicularidade |
| Todo ano | Revisar o painel desligado: terminais, poeira e aterramento |

Aspire o pó em vez de soprá-lo para dentro de patins e do painel.

## Diagnóstico

| Sintoma | Verifique primeiro |
|---|---|
| Motor vibra e não gira | Par de bobinas trocado, aceleração alta |
| Motor esquenta muito | Corrente do driver |
| Peça deslocada no meio do corte | Passos perdidos, pinhão solto ou saltando dente, peça mal presa |
| Medida sempre errada na mesma proporção | Passos por mm |
| Círculos ovais | Folga no pinhão, passos por mm de X e Y |
| Cantos fora de esquadro | Alinhamento do pórtico |
| Erro que se repete a cada 94 mm | Pinhão excêntrico ou dente danificado |
| Batida sempre no mesmo ponto | Emenda da guia ou da cremalheira |
| Pórtico trava ou range | Um lado do Y adiantado em relação ao outro |
| Plástico grudado na fresa | Rotação alta, avanço baixo, fresa cega |
| Rebarba no alumínio | Fresa cega, chapa vibrando |
| Driver entra em alarme ao acelerar | Código do alarme, fonte, esforço, aceleração |
| Marcas em degraus na superfície | Perpendicularidade do spindle |
| Alarme falso de fim de curso | Ruído, cabo solto, falta de blindagem |
| Placa perde conexão com spindle ligado | Aterramento, cabos próximos, cabo Ethernet |

## Quando a máquina não liga ou para sozinha

1. Leia a **primeira** mensagem de erro do LinuxCNC; as seguintes podem ser consequência.
2. Confira emergência, limites e alarme dos drivers.
3. Em *following error*, procure esforço excessivo, aceleração alta ou configuração incorreta.
4. Se a placa perder comunicação, confira cabo Ethernet, rede, alimentação de 5 V e latência.
5. Corrija a causa antes de religar. Não desative a entrada para contornar o aviso.

Depois de uma parada brusca, refaça a referência da máquina: a posição mostrada pode estar errada.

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

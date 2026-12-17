# Modelos de seis componentes

> Parte deste registro mudou no mesmo dia. Veja as [decisões do projeto](2026-12-16-decisoes.md).

- **Data:** 2026-12-16
- **Etapa:** 3. Lista de materiais
- **Custo:** não informado

## Objetivo

Registrar os modelos das peças e conferir se funcionam juntas.

## Peças

| Peça | Modelo | Dados principais |
|---|---|---|
| Spindle | [Tecmaf TVS-47-2.2-20](https://loja.tecmaf.com.br/spindles-inversores/motor-spindle/motor-spindle-3cv-18-000-rpm-er-20) | 2,2 kW, 18.000 rpm, 300 Hz, 7,9 A em 220 V, ER20 |
| Inversor | [WEG CFW500B07P3B2DB20G2](https://www.mercadolivre.com.br/weg-cfw500b07p3b2db20g2-inversor-de-frequencia-1-unidad-branco/p/MLB27523995) | 200 a 240 V, 7,3 A |
| Motor e driver | [Easy servo NEMA 34](https://www.mercadolivre.com.br/easy-servo-motor-de-passo-nema-34-120kgfcm-encoder-driver/p/MLB61083083) | 120 kgf·cm, encoder |
| Sensor | [Indutivo M12](https://www.mercadolivre.com.br/sensor-indutivo-pnp-12mm-24vdc-m12-contato-na-2mm-deteccao/p/MLB2108716903) | PNP, NA, 24 VCC, 2 mm |
| Cremalheira | [TMA-CHF-M1.5-Q8](https://loja.tecmaf.com.br/movimentacao-linear/cremalheira-helicoidal/cremalheira-helicoidal-furada-modulo-1-5-q8) | Helicoidal, módulo 1,5, barras de 2 m |
| Pinhão | [TMA-PH-M1.5-Z24](https://loja.tecmaf.com.br/movimentacao-linear/engrenagem-helicoidal/engrenagem-helicoidal-modulo-1-5-24-dentes) | 24 dentes, hélice esquerda |

Os anúncios do Mercado Livre não abriram por completo. Para motor e sensor, os dados vêm do título; para o inversor, do catálogo da WEG. **Confira com as etiquetas.**

## Cálculos

| O que | Antes (exemplo) | Com as peças reais |
|---|---|---|
| Avanço por volta do pinhão | 100 mm | **120 mm** |
| Passos por mm, sem redutor | 16 | **13,333** |
| Passos por mm, com redutor | 80 (5:1) | **53,333** (4:1) |

## Problemas encontrados

1. **Sensor PNP com DDCS NPN:** não funciona ligado direto.
2. **Inversor de 7,3 A com spindle de 7,9 A:** abaixo do necessário.
3. **Furo do pinhão de 10 mm:** provavelmente precisa ser aberto para o eixo do motor.

## Próximo passo

- [ ] Decidir sobre sensores e inversor
- [ ] Informar se há redutor e qual a relação
- [ ] Fotografar as etiquetas do motor, do driver e do inversor
- [ ] Conferir o sentido da hélice da cremalheira
- [ ] Confirmar se o motor do Z tem freio

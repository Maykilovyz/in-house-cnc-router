# Projeto final do Z e correção do X e do Y

- **Data:** 2026-12-16
- **Etapa:** 2. Projeto e decisões
- **Custo:** não informado

Este registro **substitui** os valores do Z e dos pulsos de X e Y dos registros anteriores.

## Eixo Z

| Item | Antes | Agora |
|---|---|---|
| Motor | NEMA 23 de 20 kgf·cm, sem freio | Kalatec HT23-401 **com freio**, a comprar |
| Redutor | 10:1 | **Nenhum** |
| Seletor do STR8 | 7, aproximado | **6**, feito para este motor |
| Passos por mm | 4000 | **400** |

Motivos: o redutor deixava o Z lento e forte demais para o fuso, e faltava o freio. Detalhes em [Eixo Z pronto para montar](../maquina/eixo-z.md).

## Erro corrigido no X e no Y

A DDCS só aceita **50 passos por mm ou mais**. O valor documentado, 33,333, não seria aceito.

| Item | Antes | Agora |
|---|---|---|
| Pulsos no HSS86 | 4000 | **8000** (`SW3` on, `SW4` on, `SW5` off, `SW6` off) |
| Passos por mm | 33,333 | **66,667** |

## Próximo passo

- [ ] Comprar motor, acoplamento, suporte, fusível, relés e temporizador do Z
- [ ] Montar e fazer os 12 testes

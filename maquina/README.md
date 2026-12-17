# A máquina em quatro partes

```mermaid
flowchart LR
    E["2. Elétrica<br/>quadro, inversor, spindle"] --> T["3. Mecatrônica<br/>DDCS, drivers, motores, sensores"]
    T --> M["1. Mecânica<br/>estrutura, guias, cremalheira, fusos"]
    N["4. NR-12<br/>proteções e parada segura"] -.-> E
    N -.-> T
    N -.-> M
```

| Parte | O que contém |
|---|---|
| [1. Mecânica](1-mecanica.md) | Estrutura, guias, patins, cremalheira helicoidal, pinhões e fusos |
| [2. Elétrica](2-eletrica.md) | Quadro elétrico, inversor de frequência e spindle Tecmaf de 3 CV |
| [3. Mecatrônica](3-mecatronica.md) | Motores com encoder, drivers digitais, sensores e controladora DDCS V3.1 |
| [4. Adequação à NR-12](4-nr12.md) | Requisitos de segurança e situação de cada um |

🔧 **Para montar o Z:** [Eixo Z pronto para montar](eixo-z.md), com peças, ligação, parâmetros e testes.

Cada página diz **o que** a máquina tem. O **como montar** está nos [guias passo a passo](../docs/00-fundamentos.md).

**Situação das peças:** ✅ confirmada · 🔎 falta o modelo ou a medida · ➕ complemento sugerido, ainda não confirmado

[← Voltar ao início](../README.md)

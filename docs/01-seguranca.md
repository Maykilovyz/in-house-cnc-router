# Etapa 1: Segurança

**Objetivo:** definir as proteções antes de construir, pois várias delas mudam o projeto. Os requisitos legais estão na [parte 4: NR-12](../maquina/4-nr12.md).

## Riscos principais

| Risco | Como reduzir |
|---|---|
| Fragmentos e fresa quebrada | Óculos de proteção sempre; anteparo ou enclausuramento |
| Enrosco na ferramenta | Cabelo preso; sem luvas, mangas soltas ou acessórios com a fresa girando |
| Esmagamento | Mãos fora da área com a máquina energizada |
| Choque elétrico | Painel fechado, aterramento e proteções corretas |
| Incêndio | Nunca deixar cortando sozinha; extintor adequado por perto |
| Cavaco de alumínio e pó | Aspiração na fonte e respirador adequado para partículas |
| Núcleo do ACM aquecido | Cavaco grande, fresa afiada; pare ao sentir cheiro de plástico queimado |
| Bordas cortantes da chapa | Luvas para manusear, **somente com o spindle parado** |
| Ruído | Protetor auricular |
| Peça solta | Fixação conferida antes de cada corte |

## Parada de emergência

- Use botão tipo cogumelo, **com trava e contato normalmente fechado (NF)**, ao alcance de quem opera.
- O botão deve atuar num circuito que remova a energia de movimento e comande a parada da ferramenta. Mandar apenas um sinal à DDCS não basta: ela não é um componente de segurança.
- Soltar o botão **não** pode religar a máquina. O rearme deve ser uma ação separada.
- Cortar a energia não freia o spindle: ele gira por inércia. Espere parar.
- Verifique se o eixo Z cai ao desligar os motores. Se cair, preveja freio ou contrapeso.

## Cuidados por causa do tamanho

- Com 6,10 m, um só botão não basta. Preveja **um em cada ponta**, no mínimo, e avalie cabo de emergência nas laterais.
- O pórtico percorre quase toda a máquina e pode prender alguém. Demarque a área e use barreiras ou sensores de presença, definidos em uma análise de risco conforme a NR-12.
- Proteja pinhões e cremalheiras: eles puxam dedos e roupas.
- Reserve cerca de 1 m livre em volta: uma área de aproximadamente **4,2 × 8,1 m**.
- Uma chapa de ACM de 1,5 × 5 m com 5 mm pesa perto de 50 kg e balança. Planeje carrinho ou ventosas e, no mínimo, duas pessoas.

## Eletricidade

- Desligue da tomada, bloqueie e **meça a ausência de tensão** antes de mexer.
- Inversores e fontes guardam carga nos capacitores. Respeite o tempo de descarga do manual.
- Ligue ao terra de proteção a carcaça da fonte, o painel, a estrutura metálica e o spindle.
- Peça a um profissional qualificado para dimensionar ou revisar a parte de rede (disjuntor, DR, cabos e contatora).
- No Brasil, use como referência a NR-10, a NR-12 e a ABNT NBR 5410.

## ACM e incêndio

- O núcleo comum de polietileno é combustível. Retire o cavaco durante o trabalho e vigie a máquina também depois do corte.
- Não misture cavaco de alumínio com pó de madeira no aspirador. Limpe-o ao trocar de material e recolha o MDF da mesa separadamente.
- Para instalar o ACM em fachadas, confira a classificação do painel ao fogo e as exigências do Corpo de Bombeiros.

## Checklist antes de cada corte

- [ ] Óculos, protetor auricular e respirador
- [ ] Peça presa, e grampos fora do caminho
- [ ] Fresa apertada e chave retirada
- [ ] Zero da peça e altura segura conferidos
- [ ] Aspiração ligada
- [ ] Parada de emergência testada no dia
- [ ] Alguém presente durante todo o corte

## Só avance quando

- [ ] Tiver os equipamentos de proteção
- [ ] Souber onde ficará o botão de emergência
- [ ] Tiver um local ventilado, com tomada aterrada e extintor
- [ ] Tiver definido quem revisará a parte elétrica de rede

---

[← Etapa 0: Fundamentos](00-fundamentos.md) · [Início](../README.md) · [Etapa 2: Projeto e decisões →](02-projeto.md)

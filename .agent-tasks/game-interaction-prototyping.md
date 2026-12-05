# Fila — prototipar e comparar interações de jogo

- **Status:** procedimento e variantes verificadas no navegador; preferência humana pendente.
- **Objetivo:** melhorar decisões de direção visual e sensação de controle
  com variantes jogáveis e feedback que explique por que uma escolha funciona.

## Escopo para refinar

1. Escolher uma interação representativa, como abrir e fechar o mapa. Definir
   o que o jogador precisa perceber ou fazer e o que deve permanecer igual
   entre as variantes: cena, câmera, dados, dispositivo e ação.
2. Prototipar abordagens realmente distintas, por exemplo uma sobreposição
   imediata, um painel que conserva parte do mundo e uma troca de tela.
   Capturar o momento anterior, a transição, o primeiro input válido e o retorno
   ao jogo. Verificar foco, possibilidade de cancelar e preferência de
   movimento reduzido.
3. Comparar as variantes em jogo. Registrar o elemento que motivou a
   preferência, o efeito na tarefa e o que evitar na próxima rodada. Pedir uma
   variação que explore esse motivo; separar gosto de comportamento observado.

## Resultado local

- [Comparação de variantes](../skills/game-ui-ux/references/interaction-variants.md)
  ligada a `game-visual-qa`. O mesmo mapa, cena e comando de fixar o
  destino foram exercitados em overlay, painel lateral e tela inteira no
  Firefox, com entrada normal de teclado e foco registrado.
- O foco abriu em “Pin depot” nas três variantes e voltou ao acionador
  ao fixar o destino ou cancelar. O painel aceitou Enter 15 ms após a
  abertura, durante a animação de 250 ms; Escape também interrompeu o
  painel. A preferência local de conforto removeu a animação (1 → 0
  animações detectadas). Setas não moveram o personagem com o overlay
  ativo; o controle voltou após fechar. Tab/Space abriu a seção de camadas
  e a mensagem de indisponibilidade, com o mapa básico ainda utilizável.
- As primeiras oportunidades de render observadas foram 18 ms para
  overlay, 5 ms para painel e 16 ms para tela inteira em uma passagem
  (oportunidade de render, sem medição da apresentação no display).
  Estados visuais e traços de entrada/foco estão em `backlog-map-*.png`,
  `backlog-movement.txt` e `interaction-trace.json` no scratch
  `~/.local/state/game-dev-skills/60786b6-backlog/`.

Faltam preferência e razões de jogadores com ordem contrabalançada,
medição de apresentação e cobertura de dispositivos além de mouse/teclado.

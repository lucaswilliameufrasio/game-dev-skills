# Fila — psicologia de jogo: primeira conquista e vontade de voltar

- **Status:** procedimentos e fluxo executável entregues; compreensão e retorno voluntário aguardam jogadores.
- **Objetivo:** aplicar princípios de motivação e aprendizado ao primeiro
  contato com o jogo e ao ciclo que o jogador escolhe repetir.

## Escopo para refinar

1. Definir a primeira conquista ligada à fantasia do jogo. Medir quando um
   jogador novo chega nela sem ajuda e se consegue aplicar a mecânica em
   uma situação diferente.
2. Observar a fricção entre intenção e ação: leitura, controles, espera e
   recuperação após falha. Distinguir barreiras de interface do desafio
   intencional que faz parte da diversão.
3. Prototipar duas voltas do ciclo com decisões diferentes e comparar o
   retorno voluntário. Considerar o ritmo e o gênero do jogo ao escolher
   métricas; sequência diária e duração de sessão não provam diversão.
4. Testar se a decisão continua interessante sem a recompensa extrínseca.
   Registrar razões para repetir ou sair sem pressionar o jogador.

## Resultado local

- [Primeira conquista e retorno](../skills/game-core-loop/references/first-value-and-return.md)
  detalha checkpoints de transferência, recuperação e saída no fluxo das
  skills existentes, sem introduzir uma skill nova.
- Em Firefox, entradas normais exercitaram dano do pacote → retry →
  entrega pelo desvio; “Play another delivery” → portão fechado no desvio
  → retry → entrega pelo atalho → “Finish”, com bônus desligado. Outra
  sessão logo após, com bônus ligado, mostrou 10 pontos ao entregar e
  permitiu sair. A segunda rodada muda a escolha correta; ambas têm
  falha recuperável. O protótipo não tem tutorial obrigatório para pular.
- Protótipo e log em `play.html` e
  `page-text-2026-12-05T04-06-49-987Z.txt` no scratch
  `~/.local/state/game-dev-skills/60786b6-backlog/`.

Os eventos são prova do fluxo, sem participantes humanos. Tempo até
primeiro valor sem ajuda, transferência, fricção e vontade de jogar
ou voltar continuam sem evidência de jogadores novos.

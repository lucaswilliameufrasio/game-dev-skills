# Fila — padrões de resposta, impacto e navegação em jogos

- **Status:** procedimentos entregues; verificações locais concluídas, confirmação em jogo-alvo pendente.
- **Objetivo:** transformar conceitos de controle e interface em escolhas
  reproduzíveis que possam ser comparadas em jogo.

## Escopo para refinar

1. **Controle de plataforma:** testar *coyote time* — aceitar um salto por
   uma janela curta depois de sair da borda — separadamente do *input buffer*,
   que guarda um comando pressionado antes de poder executá-lo. Medir tentativas
   no início, no limite e fora de cada janela com a mesma física em FPS
   diferentes.
2. **Feedback de combate:** comparar *hitstop* (pausa breve no contato) e
   *impact frame* (mudança visual breve no quadro de contato). Testar cada
   camada por si, registrar quais relógios e entradas continuam ativos e
   manter uma alternativa sem flashes ou efeitos intensos.
3. **Interface:** medir a latência percebida pela primeira reação visível.
   Em menus, usar revelação progressiva para opções secundárias e rótulos ou
   pistas que ajudem a prever o destino de uma ação. Quando uma capacidade
   opcional faltar, preservar um caminho utilizável. Em multiplayer, separar
   feedback preditivo do resultado que o servidor pode confirmar.

## Resultado local

- [Salto e contato](../skills/game-feel/references/jump-windows-and-contact.md)
  e [interações](../skills/game-ui-ux/references/interaction-variants.md)
  complementam os guias existentes de platformer, VFX e multiplayer.
- Firefox executou 18/18 casos a 120 ticks/s: 1, 12 e 13 ticks, cada
  regra isolada, com agendas de apresentação simuladas de 30/60/144 FPS
  e um hitch injetado. Os dois primeiros casos saltaram uma vez, o
  último foi rejeitado. Uma repetição em callbacks reais do navegador
  passou 6/6 a 30,02 e a 59,89 atualizações/s. Pedir 144 manteve a
  cadência local em 59,99/s. Space também acionou um salto no canvas jogável.
- Entrada real via teclado disparou contato simples, pausa, realce,
  combinação e modo conforto, com nove quadros consecutivos do canvas
  por variante. A pausa segurou o tick; o realce ocupou só o primeiro
  quadro nas duas variantes que o usam. Conforto removeu ambos. Space
  durante a combinação foi consumido na retomada em uma tentativa.
- Evidência local: `play.html`, `interaction-trace.json`, quadros
  `contact-6-*` a `contact-10-*`, `backlog-cadence.txt` e `backlog-hold-input.txt` em
  `~/.local/state/game-dev-skills/60786b6-backlog/`.

Ainda faltam ensaios com dispositivos e cadências reais do jogo-alvo,
latência percebida com participantes e confirmação/rejeição por um servidor.

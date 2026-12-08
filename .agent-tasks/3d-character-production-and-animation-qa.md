# Fila — produção e verificação de personagens 3D

- **Status:** fluxo entregue e medição validada; transição de poses no controlador de um jogo 3D verificada.
- **Pergunta:** um fluxo com medidas, animação cedo e revisões por etapa
  reduz retrabalho e melhora a qualidade do personagem importado no jogo?

## Escopo para refinar

1. **Brief visual e blocagem.** Extrair relações de proporção, silhueta e
   pontos importantes para o gameplay da referência autorizada. Registrar
   estimativas de vistas ausentes e distorção de perspectiva. Comparar
   vistas equivalentes e a câmera real do jogo antes de detalhar.
2. **Rig e movimento antes do acabamento.** Montar um ciclo curto no modelo
   simples antes de investir em materiais e detalhes. Comparar apoio,
   passagem, balanço e emenda do loop. Medir penetração vertical **e**
   deslocamento horizontal do pé durante o apoio, no referencial do chão
   e com a velocidade esperada do controlador. Rechecar pesos, poses
   extremas e transições após refinar a malha e reimportar.
3. **Revisão por etapa.** Salvar renders e arquivos editáveis; pedir
   revisão visual sem revelar de qual variante veio o resultado quando
   isso ajudar a comparar. Registrar diferenças observáveis e corrigir as
   de maior impacto. Confirmar custo, alcance e leitura no motor do jogo.

## Próxima ação

Conferir `game-character-design`, `game-asset-production`,
`game-animation`, `game-visual-qa` e `game-toolchain`. Testar um personagem
representativo com uma referência autorizada. Comparar o fluxo atual e o
proposto sob o mesmo brief e orçamento; não atribuir ganho apenas ao
tamanho do prompt. Usar as ferramentas já disponíveis e tratar geração,
auto-rig e conectores como opcionais, sujeitos ao formato, à licença e ao
custo. Se o fluxo se mostrar útil, começar com uma referência compartilhada
de produção de personagem; propor outra skill só se houver uma lacuna clara.

## Entrega e evidência

- `game-character-design` ganhou revisão por estágio, com proporções verificáveis e estimativas explícitas. `game-animation` ganhou medição de apoio no referencial do chão, alinhamento temporal e verificação depois da reimportação.
- Um rig sintético de três ossos e três malhas com pesos rígidos foi exportado para GLB e reimportado no Blender 5.3.0. Com deslocamento simulado de 1 m/s a 24 fps, a falha inserida no pé esquerdo produziu 2 cm de penetração, 3 cm de desvio horizontal máximo no plano do chão e 6 cm de percurso no apoio. O pé direito de controle ficou em zero. As amostras coincidiram na reimportação. O `GLTFLoader` e o `AnimationMixer` do Three.js r187 no Firefox reproduziram 2 cm/3 cm no esquerdo e zero no direito ao alinhar o primeiro keyframe exportado (`1/24 s`).
- O mesmo GLB renderizou no Chromium com Three.js r187 e RTX 3070 Ti. Acionei o avanço de pose e confirmei as mesmas medidas de apoio. Renders, fonte, GLB e `chromium-native-import.json` estão em `~/.local/state/game-dev-skills/backlog-60786b6/`.
- Transições e IK no controlador do jogo-alvo, perdas de qualidade após detalhamento e economia de retrabalho contra o fluxo atual continuam sem verificação.

## Evidência no controlador do jogo (08/12/2026)

- Personagem GLB de um jogo 3D: 4.152 triângulos, 1 skin com 12 juntas, 14 nós
  no grafo e 6 clipes (`guarda`, `andar`, `ataque`, `impacto`, `invocar`,
  `conjurar`); 8 imagens e ~381 KB. O esqueleto tem `shinL/R` e `legL/R`,
  **sem ossos de pé**.
- Reproduzi a transição exata do controlador: `andar` em reprodução,
  `crossFadeTo(ataque, 0.12)`, ação de ataque pausada e `mixer.update(0)` a cada
  quadro. Depois de 30 quadros, os pesos ficaram **andar = 1 e ataque = 0**; a
  pose ficou a 0 da caminhada e a 0,2796 do ataque (soma das distâncias dos
  ossos). O ataque nunca aparece.
- A correção foi verificada no mesmo probe: trocar `update(0)` por `update(dt)`
  no ramo congelado leva o ataque a peso 1 e a caminhada a 0 em ~8 quadros,
  mantendo o tempo da pose em 0,5. O `dt` já é calculado e limitado no método.
- Limitações: a reprodução usa a lógica do jogo, não a arena em execução; sem
  ossos de pé, a checagem de contato não se aplica a este rig; o comparativo de
  retrabalho contra o fluxo antigo continua pendente.

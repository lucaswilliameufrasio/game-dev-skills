# Fila — produzir sprites animados a partir de imagem e vídeo

- **Status:** processamento local e base manual concluídos; tomada gerada
  bloqueada por saldo; comparação final pendente.
- **Ferramenta candidata:** Agent Sprite Forge, versão avaliada na documentação: 0.7.0.
- **Decisão:** registrar a técnica de processamento local como [referência
  portátil](../skills/game-asset-production/references/video-to-sprite-production.md)
  em `game-asset-production`. `game-animation` continua responsável pelo
  contrato de movimento, eventos e interrupções. A recomendação de um
  gerador depende do comparativo de autoria.

## Escopo

Partir de um personagem autorizado, com pose aprovada, escala e paleta.
Comparar a extração de quadros de um clipe com a autoria ou edição manual
sob o mesmo brief. O fluxo cobre a grade nativa, transparência, pivô,
estabilidade visual e exportação do sprite composto. Não pressupõe camadas
intercambiáveis: esse contrato continua em `game-pixel-art-generation`.
O piloto de candidatos estáticos via Pixelgen tem uma hipótese separada.

## Piloto e critérios

- Começar com uma direção, um ciclo de caminhada e uma ação que toca um
  objeto, como regar. Usar o mesmo personagem, resolução e critérios nos dois
  caminhos. Medir custo e tempo total, incluindo tentativas descartadas, recorte,
  limpeza, ajustes e importação; registrar quem aprova a qualidade.
- Inspecionar a grade e a paleta a 1×, silhuetas e acessórios ao longo do
  movimento, apoio dos pés à velocidade real e quadros cortados. Conferir
  a emenda da caminhada, a volta da ação à pose neutra e o pivô ao alternar
  entre os dois clipes. Um teste com quadro cortado ou pivô errado deve falhar.
- Importar o atlas e a temporização no jogo. A simulação continua dona do
  movimento e do efeito de regar; interromper e repetir a ação não pode
  duplicar seu evento. Capturar o resultado na câmera real a 1×.
- Registrar proveniência e direitos das referências, clipes e saídas e
  condições do provedor. A licença MIT dos scripts não cobre automaticamente
  esses insumos. Quando houver clipe autorizado disponível, testar primeiro
  o processamento local antes de depender de uma rota de geração.

A versão 0.7.0 relata melhora de grade em quatro imagens e menor alteração
de células num exemplo de idle. São números do mantenedor em amostras
pequenas, ainda sem reprodução neste projeto.

## Evidência do controle local

- Um jogo 2D com sprites em atlas e renderizador Canvas, em um checkout
  isolado. Foram usados quadros CC BY-SA 3.0 adaptados de Flare
  (`antlion_small`, de Clint Bellanger), com atribuição mantida no jogo,
  convertidos para a mesma grade e a paleta do sprite-base antes de formar os
  clipes. A corrida (8
  quadros) e o golpe (4) substituíram a caminhada e o ataque porque já passam
  pelo renderizador e pela simulação do jogo. Foram testadas duas codificações
  de cada clipe em uma direção; a ordem dos quadros era conhecida.
- RGB sem perdas: a extração preservou os 12 quadros célula por célula.
  Depois da limpeza e do empacotamento, mudaram 19 células de alfa.
  H.264 4:2:0, CRF 23: a extração preservou o alfa dos 12 quadros, mas mudou
  a cor de 2.478 células opacas no total, mesmo com a paleta de saída fechada.
  `comparison.json` compara quadros com pivô normalizado, mede a emenda
  antes da revisão visual e detecta as falhas artificiais de pivô e borda.
- O adaptador inseriu os quadros RGB na tabela de sprites usada pelo Canvas
  sem mudar os eventos ou a duração de gameplay. Preservou os pixels já
  existentes no atlas; reencodar o atlas inteiro sem perdas aumentou o
  arquivo de 1,48 MB para 4,78 MB.
- `npm test` (6 testes), `npm run build` e a jornada do Chromium 159 no
  preview passaram, incluindo o cast interrompido do Mossling. Uma segunda
  jornada com o `dist` sob subcaminho registrou chamadas reais do Canvas
  para os 8 quadros importados da corrida e os 4 do golpe. Artefatos locais
  no worktree: `.runtime-artifacts/sprite-video/run-2/comparison.json` e
  `.runtime-artifacts/sprite-video/browser-traced/` (registro e capturas).
- O segundo empacotamento manteve o WebP original e adicionou uma textura
  de 15.351 bytes. Um teste no Chromium chamou o importador e o `drawCreature`
  reais e confirmou pixels idênticos para os 12 quadros da textura separada.
  A jornada embalada também passou, mas sua instrumentação não observou
  chamadas da textura separada; a cobertura explícita da jornada vale para
  o atlas combinado. O custo de carregamento em dispositivo segue em aberto.

O controle isola perdas de compressão, extração e limpeza. A base manual
existe e mede tempo e critérios, mas ainda é fraca em qualidade. Faltam
vídeo gerado, todas as direções e contato/emenda em movimento na câmera real.
Os controles da referência podem ser aplicados sem a ferramenta.

## Base manual do golpe

Autoria dirigida por agente, não por artista humano: partindo do quadro
neutro já licenciado, transformei o quadro inteiro com *squash* vertical
ancorado na linha dos pés, pequena inclinação e levantamento da perna
dianteira. Foram 5 poses (neutra, antecipação, elevação, impacto, retorno).
Duas iterações de amplitude; a primeira ficou fraca e foi descartada.
O relógio da sessão marcou 4 min 29 s entre o início e a captura no jogo,
incluindo a correção de empacotamento descrita abaixo.

- Verificações: nenhum pixel isolado; linha dos pés constante em `y = 52`;
  a pata dianteira sai do chão na elevação (largura de apoio em `y = 52`
  cai de 25 para 1 pixel); o quadro final coincide com o neutro, o que é
  aceitável num retorno à pose e foi liberado explicitamente no teste.
- O teste determinístico no Chromium chamou o importador e o `drawCreature`
  reais e comparou os 5 quadros célula por célula com o recorte esperado.
  Na jornada embalada, o Canvas desenhou os 8 quadros de corrida e os 5 do
  golpe. Captura: `browser-manual/mossling-swing.png` no worktree.
- Defeito encontrado e corrigido no piloto: um quadro sem a marca de textura
  faz o renderizador buscar o atlas antigo nas novas coordenadas. A jornada
  continuava "passando" e desenhava outro recorte; só a checagem por origem
  do desenho revelou o erro. É a razão de o teste comparar a imagem de
  origem, não apenas o resultado visual da jornada.
- Limite de qualidade: em 2× a animação lê como um balanço curto, bem menos
  dinâmica que os 4 quadros originais do jogo. Serve como base de tempo e de
  critérios, não como substituição aceita. Nenhum artista humano avaliou.
  Artefatos: `run-2/manual-stomp/` (poses, prévias e `poses.json`) e
  `run-2/manual-mossling-pilot.{png,json}`.

## Tentativa de geração

A tomada autorizada usaria uma pose CC BY-SA 3.0 do Mossling como primeiro
e último quadro, com um golpe único, câmera fixa e retorno à pose neutra.
O input de 1280 × 720, com fundo magenta e escala inteira de 8:1, foi
preparado em `.runtime-artifacts/sprite-video/generated-stomp-01/stomp-job/`
no worktree do piloto. O gerador padrão retornou `User not found`; a rota
alternativa escolhida, um modelo de vídeo da OpenCode API, exige saldo
próprio e a conta está sem saldo. Não há modelo de vídeo na assinatura Go
usada nesta sessão, e o gerador de vídeo do Blender está desligado. O clipe
e a comparação com autoria manual seguem pendentes: precisam de saldo,
de outro provedor com créditos, ou de uma tomada gerada fora desta sessão.

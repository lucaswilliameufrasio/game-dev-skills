# Fila — LOD de cenário com impostores recortados

- **Status:** procedimento entregue, hipótese medida em GPU local e testada no quadro de um jogo 3D; outros tiers pendentes.
- **Hipótese:** quando a GPU gasta muito trabalho processando pixels
  transparentes ao redor da silhueta, um impostor de recorte justo pode custar
  menos que o quad tradicional, mesmo com mais vértices próximos.

## Aplicações para investigar

1. **Desempenho de vegetação e cenário distante.** Comparar o quad atual,
   recortes radiais e faixas trapezoidais assimétricas. Testar um triângulo
   conservador para objetos com poucos pixels na tela. Incluir uma árvore
   irregular e um segundo tipo de objeto estático com grandes áreas vazias
   para verificar se a técnica vale além da vegetação.
2. **LOD guiado pela câmera e pela leitura do cenário.** Revisar altura do
   jogador, câmera aérea, zoom e passagem entre níveis de detalhe. Preservar
   silhuetas que ajudam na navegação. Verificar cintilação, cortes, saltos na
   transição e sombras; usar a malha ou o quad de fallback fora dos casos
   cobertos.
3. **Produção e validação de assets.** Prototipar um bake multivista com alfa
   e, quando necessário, normal e profundidade. Checar se os recortes cobrem
   a silhueta inclusive entre vistas, com filtragem e quantização. Se um
   recorte ficar inválido após rebake ou falhar pela posição da câmera,
   manter o fallback.

## Resultado local

- [Impostores recortados](../skills/game-shaders/references/cutout-impostors.md)
  descreve bake, cobertura, fallback, percurso visual e experimento pareado.
- Protótipo OpenGL/EGL em RTX 3070 Ti (driver 620.70.06): árvore irregular
  e arco, seis vistas alfa por objeto (3 azimutes × 2 elevações), mipmaps,
  mistura entre vistas, sem sombras/AA. Em 1280×720, 2.800 instâncias,
  dois draws, 18 amostras por modo após aquecimento: p95 do passe GPU
  de 0,318 ms no quad (16.800 vértices submetidos), 0,187 ms no radial
  (117.600) e 0,177 ms nas faixas (235.200). Sonda do quad em 640×360:
  0,081 ms. Na cena esparsa o p95 ficou entre 0,003 e 0,004 ms.
  No caso de tamanho pequeno, o quad (0,015 ms p95) superou o triângulo
  conservador (0,026 ms, 8.400 vértices). Atlas R8 com mips:
  305.830 bytes estimados, incluindo duas camadas de teste.
- A primeira interpolação de UV mostrou divergências esparsas. Com o
  mesmo UV derivado da posição de tela para todas as geometrias, houve
  zero pixels divergentes em 42 casos por objeto/recorte e nos 48
  quadros da rota comparada ao quad. Uma ramificação fora do recorte
  antigo após rebake divergiria em 423 pixels; o fallback por quad
  zerou a divergência.
- Experimento separado na rota: faixas fixas vs troca para triângulo
  com histerese (quadros 23 e 28). p95 do passe em 48 pares:
  0,135 ms fixo e 0,136 ms com troca. Sem ganho no p95 da rota.
  Traços, código de bake/renderer e capturas em movimento
  (`route/impostor-motion.mp4`) em `~/.local/state/game-dev-skills/60786b6-backlog/`.

O tempo medido é de passe GPU. Faltam p95 de frame de um jogo,
outras classes de hardware, sombras/AA finais, normal/depth e
fallback por malha fora do envelope de câmera. O bake local usa
formas procedurais projetadas e não substitui validar assets reais.

## Teste no quadro de um jogo 3D (08/12/2026)

- Jogo em Three.js, 1280×720, dpr 1, GPU de mesa (RTX 3070 Ti via Vulkan no
  Chromium). Cena com **119 draws e 138.506 triângulos**; o cenário estático já
  sai em **53 lotes instanciados**.
- A vegetação de recorte é **um único lote instanciado**: 465 instâncias de 2
  triângulos com `alphaTest` 0,43. Não há redução de draw a ganhar; o único
  vetor seria trabalho de fragmento na área vazia do quad.
- O quadro do jogo ficou em **p95 de 16,7 a 16,8 ms nas seis condições** —
  base, recorte escondido, cenário estático todo escondido, metade da resolução
  e as repetições. A cadência é compatível com o vsync de 60 Hz: esconder o
  cenário não acelerou a apresentação. Isso **não mede a folga de trabalho por
  quadro**, então não prova que não há orçamento recuperável.
- Medida de render em rajada (20 desenhos por amostra, `gl.finish`, mediana de
  5 rodadas): **0,60 e 0,50 ms** na base, **0,28 ms** com todo o cenário
  estático escondido e **0,65 ms** em metade da resolução. Os dois valores de
  base e os 0,55/0,52 ms sem o recorte ficam dentro do ruído da medida.
- Reduzir a resolução à metade **não produziu ganho mensurável** na rajada, o
  que não exclui limitação por fragmento encoberta pelo ruído; o que se pode
  afirmar é que essa rajada não responde à resolução e, por isso, não decide a
  hipótese do impostor. A evidência de GPU que sustenta a técnica continua
  sendo o protótipo pareado, em que ela estava fragmento-limitada.
- Limitações: o teste cobre uma cena, uma resolução e uma GPU de mesa; tiers de
  hardware fraco, mobile e a passagem de LOD em movimento não foram medidos. O
  resultado é que **não houve ganho mensurável na cena, resolução e GPU
  testadas**; ele não cobre o jogo inteiro e não mostra que a técnica falhe.

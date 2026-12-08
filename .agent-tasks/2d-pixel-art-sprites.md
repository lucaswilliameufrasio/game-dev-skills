# Fila — sprites de pixel art 2D a partir de modelos 3D

- **Status:** fluxo entregue e validado em protótipo; importado no runtime de um jogo 2D.
- **Objetivo:** usar um modelo 3D como etapa de produção para gerar sprites
  e animações direcionais, mantendo a arte e o jogo final em 2D.

## Escopo para refinar

1. Partir de vistas ortográficas consistentes, com escala, paleta e silhueta
   definidas. Usar modelagem manual, procedural ou assistida para reconstruir o
   volume; usar a pixel art original como referência de textura e detalhes.
2. Mapear as vistas no modelo e corrigir áreas ocultas, emendas e detalhes que
   mudam de leitura ao girar. Renderizar na resolução-alvo com câmera
   ortográfica, amostragem por vizinho mais próximo e fundo transparente.
3. Exportar uma folha de sprites com ordem dos ângulos, dimensões e pivô
   consistentes. Importar no motor escolhido e inspecionar a animação no jogo,
   no tamanho real de exibição.
4. Começar com um objeto rígido e assimétrico para validar a técnica: checar
   legibilidade da silhueta, detalhes de frente e verso, tremulação dos pixels
   e deslocamento do pivô durante a volta. Registrar quando desenhar ângulos à
   mão dá um resultado melhor.

## Próxima ação

Verificar o que já existe nas skills de produção de assets e de animação.
Prototipar a conversão de um único objeto autorizado em uma folha de oito
direções antes de decidir se o fluxo merece uma skill própria. Manter um
caminho com ferramentas locais; geração de malha por IA é opcional.

## Entrega e evidência

- O fluxo entrou em `game-asset-production/references/orthographic-sprite-baking.md`. O protótipo usou um prop assimétrico original com marca frontal, detalhe traseiro e peça deslocada. Blender 5.3.0 renderizou oito direções de 32×32 com alfa binário; a etapa de composição reduziu 18 cores opacas do render a quatro. Os oito quadros são distintos e cabem na célula sem cortar a silhueta.
- No Firefox, o Canvas carregou o atlas local e percorreu `S → SW → W → NW → N → NE → E → SE → S` com o pivô fixo `[16,24]`. A folha mostra detalhes diferentes de frente e verso; a caixa opaca muda com a perspectiva e por isso não serve de pivô. Fonte editável, atlas, metadados e captura ficaram em `~/.local/state/game-dev-skills/backlog-60786b6/`.
- A amostra cobre bake e reprodução 2D local. Não houve build do jogo-alvo para conferir o importador nem comparação de tempo e leitura com ângulos desenhados à mão.


## Evidência no runtime-alvo (08/12/2026)

- Levei o atlas assado de oito direções (32×32 por célula, pivô `[16,24]`) para
  o Canvas de um RPG 2D isométrico, desenhado a 1:1 sobre um marcador de chão.
- Girei a câmera pelos oito passos: o jogo escolheu **8 índices distintos**
  (`0 → 7 → 0`), sem repetir vista adjacente. Na inspeção visual, o pivô
  aparentou permanecer no marcador durante a volta; o desvio não foi medido.
  Frente e verso mostram detalhes diferentes (marca frontal e peça deslocada).
- Custo: **1 `drawImage` por objeto por quadro**. O atlas ocupa 647 bytes em PNG
  e 32 KB em RGBA8 decodificado.
- Limitações: a injeção foi de teste, não um objeto de produção; o desenho a
  1:1 deixa o prop menor que os objetos do mundo (escala inteira 2× seria a
  escolha de jogo). Continua faltando o comparativo de tempo e leitura contra
  ângulos desenhados à mão.

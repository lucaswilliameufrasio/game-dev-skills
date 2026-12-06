# Fila — avaliar biblioteca paramétrica de assets 3D

- **Status:** bake e importação verificados em protótipo e em um app real; comparação de autoria e orçamento em aparelho-alvo pendentes.
- **Candidata à avaliação:** Polyfork.
- **Pergunta:** a biblioteca melhora a aquisição de assets e a produção de
  variantes em jogos a ponto de complementar as skills existentes?

## O que verificar

1. Selecionar um asset útil de cenário e duas variações obtidas pelos parâmetros.
   Conferir os termos por item, incluindo uso comercial, derivados, atribuição
   e redistribuição dos exports. Gratuito para baixar não comprova esses direitos.
2. Testar a exportação em formato comum e o importador real de um jogo. Medir
   escala, pivô, materiais, dimensões, custo da malha e texturas, e verificar se
   as variantes preservam o orçamento adotado pelo jogo.
3. Repetir a geração com os mesmos parâmetros. Verificar se os exports podem
   ser versionados e distribuídos sem depender do catálogo ou do código
   procedural externo no runtime.

## Próxima ação

Comparar o resultado com o fluxo já descrito em `game-asset-acquisition` e
`game-asset-production`. Se um teste incorporável mostrar valor e a licença
for compatível, atualizar a referência da skill que já cobre o trabalho. Só
propor uma skill própria se houver um fluxo novo que as existentes não acomodem.

## Entrega e evidência

- Li o item público **Wooden Crate (Cozy Farm)** e os termos oficiais da Polyfork, revisão de novembro de 2026. Para os GLBs low-poly deste item, incluindo variantes assadas, a opção CC BY 4.0 permite uso comercial, modificações e redistribuição com crédito e indicação das mudanças. A licença própria permite uso comercial e alterações sem crédito, mas restringe distribuir os arquivos como assets avulsos. Módulos `.mjs` e edições HD não recebem a opção CC BY. A orientação entrou em `game-asset-acquisition/references/parametric-libraries.md`.
- Baixei o GLB padrão e duas variantes (`lid=true` e `season=winter`) pelo fluxo público gratuito. Uma segunda requisição de `lid=true` retornou bytes idênticos (mesmo SHA-256); isso não distingue geração determinística de resposta de cache.
- Blender 5.3.0 e o importador Three.js r187 confirmaram 308/380/488 triângulos. Base e tampa medem 0,600 m em cada eixo; o inverno chega a 0,616 m de altura. A origem dos três ficou no piso; a variante perde o nome de nó do original e recebe um nome genérico. Cada GLB trouxe um material com cores por vértice e sem mapas externos. Blender renderizou os três; no Firefox os GLBs carregaram de arquivos locais servidos via loopback, sem módulo procedural ou CDN em runtime.
- Também renderizei as três variantes no Chromium, Three.js r187 e RTX 3070 Ti. Nenhuma requisição saiu do loopback; as capturas mostram a base, a tampa e a neve, com 5 draws para a cena inteira em cada pose de teste. O número não isola o custo da caixa nem representa o jogo-alvo. Evidências em `chromium-native-import.json` e `chromium-crate-*.png` no scratch `~/.local/state/game-dev-skills/backlog-60786b6/`.
- Colisão, tempo de autoria comparativo e orçamento no jogo-alvo continuam sem verificação.

## Piloto em um app real — 2026-12-06

- Em um checkout isolado de `7b747fd`, os GLBs base, tampa e neve
  substituíram visualmente o lote de decoração do app, preservando
  as posições e IDs da fazenda de teste. Usaram o material compartilhado do
  jogo com cores por vértice. Os três apoiaram no piso e couberam na célula de
  2,05 unidades. Um clique no caixote com tampa abriu o inspetor real; a ação
  de guardar moveu o ID correspondente para o campo de itens guardados da API local.
- Chromium 159, Three.js r187 e RTX 3070 Ti (ANGLE/Vulkan): as variantes
  enviaram 308/380/488 triângulos por instância, contra 536 dos jardins
  usados como controle. As draw calls da cena se mantiveram constantes por
  tamanho de tela: 309 em 1280×800 e 368 em 390×844. O caixote de neve
  também manteve as 368 draw calls com 114 e 228 instâncias no viewport
  estreito; 114 é a cota de decoração sem cercas da fazenda de 64 canteiros
  testada, e 228 é uma carga sintética de render, não um layout permitido.
- Menos triângulos não significaram uma geometria menor: os buffers de
  atributos e índices custaram 35–73 kB por variante compartilhada, contra
  20 kB do controle. Em amostras curtas com a mesma sequência de zoom,
  todos os p95 de callback ficaram em 33,4 ms. Isso não demonstrou ganho
  de frame, consumo real de memória de GPU ou custo num celular físico.
- Fica validada a compatibilidade com o lote e a seleção do jogo. O jardim
  mede o custo da cena existente, mas não substitui um caixote autorado sob
  o mesmo brief para comparar tempo e qualidade. Também faltam leitura após
  ajuste de escala/paleta, colisão física e medição em hardware-alvo.
  Evidência local: `outputs/asset-production-pilot/` no checkout isolado;
  `vulkan/measurements.json` contém as 12 observações.

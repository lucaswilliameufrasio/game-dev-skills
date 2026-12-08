# Fila — skill de geração modular de pixel art para jogos 2D

- **Status:** skill, roteamento e protótipo entregues; composição medida no runtime de um jogo 2D.
- **Objetivo:** criar personagens em pixel art com peças intercambiáveis e
  animações reutilizáveis, a partir de uma referência 2D autorizada.

## Escopo para refinar

1. Definir resolução nativa, grade, paleta, iluminação e silhueta a partir
   de um personagem aprovado. Separar corpo, cabelo, roupa e equipamentos
   em camadas com pontos de encaixe, pivô comum e ordem de desenho por
   direção e pose.
2. Separar aparência dos dados de movimento. Compor as peças por código,
   com saída reproduzível. Testar dois visuais com a mesma caminhada e
   uma segunda ação. Começar com oito direções; subir para 16 só se os
   ângulos intermediários melhorarem a leitura ou o movimento. Espelhar
   apenas onde a assimetria e o sentido da ação forem preservados.
3. Gerar atlas ou compor em runtime conforme o custo medido. Importar no
   motor e verificar, no tamanho real: pivô, encaixes durante a animação,
   troca de camadas, equipamento de um lado só e consistência da paleta.
   Conferir que os quadros não mudam os eventos nem as regras de colisão.

## Próxima ação

Fazer um protótipo pequeno com um corpo e duas combinações de roupa ou
equipamento. Comparar o tempo de criar a segunda variante e o custo de
memória e desenho com um atlas convencional. Aproveitar `game-art-direction`,
`game-asset-production` e `game-animation` para definir critérios da skill
nova. Manter esta técnica 2D separada da tarefa de renderizar modelos 3D
como sprites. Geração assistida é opcional; o fluxo não depende de um modelo
ou serviço específico.

## Entrega e evidência

- `game-pixel-art-generation` cobre contrato de poses e camadas, duas aparências, equipamento assimétrico, eventos e critérios para escolher atlas ou composição em runtime. O tópico `modular-pixel-art` tem fixture positiva e casos negativos exatos para bake 3D→2D e rig 3D.
- A fixture HTML roda direto do disco. No Firefox, 64 células (8 direções × 2 ações × 2 poses × 2 roupas) bateram pixel a pixel entre a composição e o atlas. Paleta, amostra de oclusão do equipamento e apoio acima do piso foram verificados. Troquei a roupa durante a caminhada e durante o gesto, completei a volta e alternei atlas/camadas. O evento `footstep` permaneceu único; o gesto acrescentou só `gesture`; a fase nas trocas e o collider permaneceram fixos.
- O atlas da amostra ocupa 256×256, equivalentes a 256 KiB em RGBA8 sem compressão. É uma estimativa de armazenamento sem mipmaps, não memória residente medida. Não houve baseline de autoria convencional, importador do jogo-alvo nem medição comparável de draws ou memória; a fixture prova o contrato de composição.


## Evidência no runtime-alvo (07/12/2026)

- Um RPG 2D isométrico em Canvas já compõe o guerreiro por camadas em tempo de
  execução. Medi o caminho real de desenho (`drawWarrior`) em 24 combinações de
  corpo, manto, arma e escudo: **8 direções distintas** e **24 aparências
  distintas**, usando apenas **2 atlas compartilhados** (armadura e túnicas).
- Custo de desenho: **6–7 chamadas `drawImage` por quadro** do personagem (7 com
  escudo; 6 sem). Um atlas assado da mesma aparência custaria 1 chamada.
- Memória: os dois atlas ocupam **1,75 MB em WebP** e **20,8 MB em RGBA8
  decodificado**. A estimativa de um atlas assado para as 24 combinações, 7
  ações e 8 direções, no maior quadro observado (70×53), seria de **81,5 MB em
  RGBA8** — cerca de 4× os pixels decodificados atuais, antes de compressão.
- A troca de aparência não cria imagens por combinação: uma nova cor de manto
  exige apenas as camadas de túnica (uma por tipo de corpo), não novas imagens
  por arma, escudo ou direção. O custo de autoria da segunda variante fica
  restrito à peça, não ao personagem inteiro.
- Limitações: a troca de equipamento durante a caminhada/ação pela interface
  real não foi exercitada nesta rodada; eventos e collider continuam na
  simulação, e o caminho de desenho só lê o equipamento. O tempo de autoria
  humano não foi medido. A estimativa assada é RGBA sem compressão; WebP do
  conjunto assado não foi gerado.

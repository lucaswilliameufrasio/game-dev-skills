# Fila — geração local de candidatos a assets em pixel art

- **Status:** triagem concluída; piloto com geração e importação pendente.
- **Candidata à avaliação:** Pixelgen, interface de exploração para RD Flow 64.
- **Decisão inicial:** uma referência opcional em `game-pixel-art-generation`
  se o piloto mostrar um fluxo reaproveitável. A geração de candidatos é
  anterior ao contrato de poses, pivôs, camadas e atlas que a skill já cobre.
  `game-asset-acquisition` continua responsável pela proveniência e licença.

## Hipótese e piloto

Testar se a exploração de variações economiza tempo até um prop 2D utilizável
no jogo. Começar com um ícone ou prop estático, em um projeto que já use pixel
art. Fixar perspectiva, grade nativa, iluminação, paleta e fundo; comparar com
a autoria manual sob o mesmo brief e critério visual. Contar o tempo inteiro,
incluindo seleção, limpeza de alfa, correção de perspectiva, alinhamento e
importação. Registrar taxa de aceitação e motivos de descarte. Reavaliar a
necessidade de uma skill própria apenas se o fluxo for distinto e útil com
mais de uma ferramenta ou em mais de um projeto.

- Conferir a versão do modelo e da interface, direitos dos insumos e saídas,
  VRAM, RAM, disco, tempo a frio e tempo após o carregamento. O modelo desenha
  em 64×64; o leitor de prompts também ocupa espaço. Uma imagem rápida não
  prova um lote coerente ou que o asset ficou pronto mais cedo.
- A licença do RD Flow 64 v1.0, de 25/11/2026, distingue os pesos e seu uso
  comercial das imagens já geradas, que podem ser usadas comercialmente
  conforme os termos. Não embutir ou chamar os pesos num produto comercial
  sem autorização específica; a licença também veda treino com as saídas.
- Importar um candidato no pipeline real e testar no tamanho de jogo.
  Consistência entre ângulos, animação e bordas de tiles exige provas próprias;
  não extrapolar de um ícone estático. O gerador não precisa acompanhar o jogo.

# ADR 0007 — Grade vertical, capas e publicação FDE

Data: 22/12/2026. Estado: adotada. PRD v0.6; Spec 001 v3.

O usuário autorizou publicar o FDE, layout e todas as capas, com commit e push. Esta decisão sucede a restrição de rascunho da ADR 0006.

Reutilizar a grade CSS existente para catálogo, trilhas e caminhos. Remover controles e estilos exclusivos de carrossel, preservando regiões acessíveis, ordem editorial e links. Usar uma coluna em telas estreitas e múltiplas colunas conforme o espaço disponível. Preservar player, IDs e chave de progresso.

Gerar capas tipográficas vetoriais próprias para os 11 cursos, com SVG editável e exportações PNG/JPEG de 1200×630. Versões sociais v2 evitam reutilizar URLs de imagens antigas em caches. O gerador usa apenas a biblioteca padrão Python e ImageMagick instalado, sem dependência de runtime adicionada ao site. Não utiliza imagens ou vídeos copiados de terceiros.

Publicar o FDE após LangSmith em devs, com instruções das práticas nos campos de descrição existentes. Agentes continua como revisão opcional, sem mudança dos vínculos anteriores. As metas do exercício não são provas automáticas nem bloqueiam progresso. Histórico do rascunho permanece local; somente material de curadoria e evidências selecionadas são versionados.

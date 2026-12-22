# Capas temáticas v3 — 22/12/2026

Pedido: publicar as imagens diferentes por curso, com commit e push. Executor: Codex/root.

Onze artes previamente geradas foram inspecionadas e associadas individualmente aos cursos. Foram feitas apenas adequações de tamanho (1200×630) e compressão. As imagens não receberam elementos novos. Títulos continuam nos cartões e páginas.

Mapeamento e hashes: `capas-tematicas-v3.json`. As capas PNG e imagens sociais JPEG usam nomes v3 para evitar reutilização do cache v2. As páginas estáticas passam a usar o campo cover do catálogo, como a home. Capas antigas permanecem disponíveis para links históricos; `generate-thumbnails.py` gera somente a antiga versão tipográfica v2.

Validação: 35 testes automatizados; build de 11 páginas; 11 capas carregadas antes de rolar em 390 e 1440 px. Teste verifica dimensões, formatos, correspondência com o catálogo e conteúdo binário distinto nas 11 capas. Imagens sociais abaixo de 600 KB. Nenhuma aula, ID de progresso, ordem, player ou administração foi alterada.

Publicado em https://iaflix.vercel.app: commit de produto 4c1d529; implantação dpl_4xRCzwVFwFfVXRUzjCTjW3AQ9k5R em READY. Conferidos via HTTP os hashes de 22 arquivos públicos e as referências v3 nas 11 páginas, além do catálogo. Evidência: capas-tematicas-v3-producao.json. Prévia dentro de conversas reais do WhatsApp/LinkedIn não foi testada; essas plataformas controlam seu cache.

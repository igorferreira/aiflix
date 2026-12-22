# FDE, catálogo vertical e capas — 22/12/2026

Igor autorizou publicar todas as alterações, incluindo FDE, com commit e push. A autorização substitui a restrição inicial de rascunho. Execução: Codex/root, sem agentes delegados.

## Entrega

- Grade responsiva substitui os carrosséis da home e trilhas. Mantidos agrupamentos, ordem relativa, foco e acesso livre.
- Onze capas originais em SVG editável, PNG e JPEG social (1200×630), geradas por `scripts/generate-thumbnails.py`. As imagens sociais usam URL v2 para renovar o cache.
- FDE independente, após LangSmith em IA para Devs: oito módulos, 16 vídeos do YouTube e 9h33min46s confirmados. Práticas do IAFLIX nas descrições, com API simulada, dados sintéticos e revisão humana. Nenhum copiloto implementado.
- Preservadas as alterações locais anteriores: sete aulas adicionais de LangChain/LangGraph/LangSmith e suporte de fontes externas já documentado na ADR 0005. Todas as aulas atuais, incluindo FDE, continuam no YouTube.

## Contagens

| Referência | Cursos | Módulos | Aulas | Trilhas | Criadores | Learn paths |
|---|---:|---:|---:|---:|---:|---:|
| Git anterior (`7e6e02c`) | 10 | 21 | 59 | 7 | 10 | 1 |
| Pasta local antes de FDE | 10 | 21 | 66 | 7 | 10 | 1 |
| Entrega | 11 | 29 | 82 | 7 | 10 | 1 |

O alias público `iaflix.vercel.app` estava preso a uma implantação antiga, com sete cursos e 51 aulas. A publicação desta entrega deve atualizar o alias para a implantação do commit enviado.

## Validação local

- `npm test`: 35 testes aprovados; nenhum ignorado.
- `npm run build`: 11 páginas de curso geradas; validação do esquema concluída.
- `tests/qa-browser.mjs`: 227 verificações aprovadas. Inclui home/trilhas/curso, teclado, iframe e créditos de cada aula FDE, progresso após recarga, armazenamento corrompido/bloqueado, 320/768/1440 px. API administrativa interceptada; não comprova persistência administrativa real.
- `tests/qa-thumbnails.mjs`: 11 capas carregadas antes da rolagem em 390 e 1440 px.
- T3 Preview: 11 capas visíveis e sem rolagem lateral em 320/768/1440 px; uma, duas e quatro colunas, respectivamente.
- Catálogo: 82 IDs de vídeo únicos; FDE com aulas 01–16 na ordem, autoria e links diretos; duração total 34426 segundos.
- Reprodução real local: 16/16 aulas FDE iniciaram no player IAFLIX, com avanço observado. Evidência anterior à mudança de layout em `evidencias/fde/reproducao-local.json`.
- Perfil anônimo de teste: marcar/desmarcar, recarregar e conservar o progresso de curso anterior confirmados durante a validação do rascunho.
- `git diff --check`: sem erros.

Uma primeira execução de QA falhou na asserção de foco após navegação. A repetição no servidor do checkout Git passou sem alteração de produto; a execução final ampliada para FDE também passou. Não houve correção especulativa de foco.

## Fontes e limites

A tabela completa dos 16 vídeos, títulos originais, canais, idiomas, legendas, durações e atividades está em [curadoria-fde-v1.md](curadoria-fde-v1.md). Os registros JSON ficam em `docs/evidencias/fde/`.

Não houve visualização integral das 9h33min46s: curadoria baseada em metadados, descrições e capítulos, com reprodução inicial de cada vídeo. Disponibilidade e legendas podem mudar no YouTube. Testes locais não equivalem a aceite dos clientes-piloto.

## Publicação

Commit, push, implantação e verificação do alias em execução. O resultado remoto será acrescentado após conferir a URL pública.

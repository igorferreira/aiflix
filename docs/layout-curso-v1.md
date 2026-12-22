# Layout de curso v1 — 22/12/2026

Pedido: corrigir o layout após a revisão da página do FDE. Executor: Codex/root.

A capa e a ação Assistir à primeira aula passam para o cabeçalho do curso, antes da descrição completa. Desktop usa duas colunas; celular empilha imagem e ações. Descrição integral permanece acessível em Sobre este curso, com details/summary nativos e suporte de teclado. Módulos ficam abaixo, sem a coluna vazia à esquerda. Durante uma aula, o cabeçalho compacto evita empurrar o player para baixo. Compartilhamento mantém a URL estática com metadados do curso.

Validação local: 35 testes unitários; build; 241 verificações no navegador. Regressão cobre capa carregada, ação visível e ausência de overflow em 320, 375 e 1440 px, além de abrir a descrição. Em 375×900, capa começa em y=246 e o botão termina em y=524; antes, a capa começava em y=1054. Inspeção visual desktop e celular concluída. Testes existentes cobrem navegação, player e progresso; não houve nova reprodução integral dos vídeos.

Pedido ampliado: ajustar espaçamento entre links em todas as páginas dos cursos. Links de aulas têm altura mínima de 44 px, espaçamento vertical e separadores. Compartilhamento e autoria têm alvos de toque de 44 px; páginas estáticas usam a mesma classe lesson-list.

Validação ampliada: as 11 páginas SPA e suas 11 versões compartilháveis foram verificadas em 390 e 1440 px; todos os links de aula têm ao menos 44 px e nenhuma página apresenta overflow horizontal.

Publicação e verificação remota em execução.

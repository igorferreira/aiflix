# Tarefas — aiflix

> Versão: v2 · Data: 14/11/2026 · Fonte: PRD.md v0.3 e AGENTS.md.

## Objetivo e limites

Entregar uma vitrine de cursos próprios de IA, organizada para profissionais brasileiros, com vídeos no YouTube. O MVP inclui catálogo por trilha, curso com módulos e aulas, player com tela cheia e progresso local básico. Não inclui contas de alunos, progresso em nuvem, certificados, streaming próprio, busca avançada, gamificação, aplicativo móvel ou cobrança.

O pedido atual autoriza repositório público e publicação Vercel, além da consolidação SDD. Execução de infraestrutura e implantação funcional do produto são resultados distintos. O quadro abaixo é a fonte de status e responsáveis; checkboxes históricos não significam execução de aplicativo.


## Quadro de gestão dos pedidos — fonte atual de status

Status: `concluída` exige evidência; `em andamento` identifica execução real; `planejada` tem responsável previsto, sem agente executando; `bloqueada` indica insumo/decisão ausente. Atualize status, agente e evidência a cada transição. Não atribua execução a um agente apenas por existir no catálogo. Todas as tarefas se vinculam ao PRD v0.3 e às specs indicadas.

| ID | Pedido / tarefa | Status | Agente responsável / executor | Dependência e evidência |
|---|---|---|---|---|
| DESC-01 | Publicar as 11 descrições breves aprovadas; commit e push | concluída e publicada | Codex / root (executor) | a711e0a; 35 testes; catálogo e 11 páginas/metadados conferidos em produção; docs/descricoes-cursos-publicacao.json |
| LAYOUT-04 | Corrigir layout dos cursos e espaçamento entre links em todas as páginas; publicar | concluída e publicada | Codex / root (executor) | 98f093d e 3eb9b6b; 35 testes, 241 checks; 11 cursos em 375/1440 px conferidos em produção; docs/layout-curso-v1.md |
| CAPAS-03 | Publicar 11 artes temáticas diferentes nos cursos e compartilhamento, commit e push | concluída e publicada | Codex / root (executor) | 4c1d529; 35 testes; capas em 390/1440 px; 22 hashes públicos e 11 páginas conferidos; docs/capas-tematicas-v3-producao.json |
| UX-FDE-PUB-01 | Publicar FDE, substituir carrosséis por grade vertical e criar todas as capas; commit e push | concluída e publicada | Codex / root (executor) | Autorização de 22/12/2026; ADR 0007; 35 testes e 227 checks; a7e3889; deploy READY e alias conferido; docs/publicacao-fde-2026-12-22.md |
| FDE-01 | Curar 16 vídeos e preparar curso FDE independente em rascunho isolado; validar localmente sem publicação | concluída (rascunho local; sem publicação) | Codex / root (executor) | drafts/fde-v1/README.md e CURADORIA.md; 16 reproduções com avanço, 35 testes, build isolado, progresso e 1440/375 px; catálogo original preservado por SHA-256; revisão baseada em descrições e capítulos |
| DOC-01–05 | Especificação inicial, backlog e ADR 0001 | concluída | DevSquad da rodada anterior | Artefatos v1 e registro do Passo 003; só documentação |
| DOC-06 | Incorporar todos os novos pedidos no SDD | concluída | devsquad-lead / sdd_scope_update | PRD v0.3, Spec 001 v2, Spec 007 v1, ADR 0002 |
| DOC-07 | Gestão por status e agente neste TASKS.md | concluída | devsquad-lead / sdd_scope_update | Este quadro; preservar histórias detalhadas abaixo |
| INF-01 | Criar/verificar GitHub público aiflix | concluída | root, função DevSecOps | https://github.com/igorferreira/aiflix público; evidência em docs/publicacao-2026-11-14.md |
| INF-02 | Manter checkout Git fora do Drive e publicar arquivos autorizados | concluída (bootstrap) | root, função DevSecOps | /home/igorferreira/projetos/aiflix; commit inicial 0bcb05964ed3b41a826f69b9edf1d4f5f3b8ee7c; sincronização da nova revisão documental pela raiz |
| INF-03 | Criar projeto e publicar na conta Vercel de Igor | concluída (landing) | root, função DevSecOps | Produção READY em https://aiflix-topaz-nine.vercel.app; / e /styles.css 200, comparação local confirmada; aplicação ainda pendente |
| INF-04 | Atribuir endereço solicitado https://aiflix.vercel.app | bloqueada | root, função DevSecOps | Alias recusado HTTP 400 alias_in_use; produção alternativa ativa; depende de liberação do endereço ou nova escolha de Igor |
| US-01 | Catálogo completo e agrupamentos por referências | planejada | devsquad-frontend (previsto) | Spec 001 v2, CA01/CA05/CA13/CA14 |
| US-02 | Curso independente, módulos e aulas | planejada | devsquad-frontend (previsto) | Spec 001 v2, CA02/CA13 |
| US-03 | Player YouTube, tela cheia e fallback | planejada | devsquad-frontend (previsto) | CA03/CA09/CA12; conteúdo real para teste |
| US-04 | Conclusão manual local reversível | planejada | devsquad-frontend (previsto) | CA04/CA09; retomada fase 002 |
| US-05 | Validar catálogo e procedimento editorial | planejada | devsquad-frontend (previsto) | Schema 2 e CA05/CA12 |
| CUR-01 | Pesquisar referências de IA no iBest Brasil e confirmar canais YouTube | planejada (continuação) | DevSquad / curadoria (previsto); levantamento inicial por root | Fonte oficial https://app.premioibest.com/votacao/autoridade-ia; registro em docs/pesquisa-ibest-2026.md; distinguir ano, TOP10, voto popular e academia, sem ranking inferido |
| CUR-02 | Definir uso das referências: inspiração editorial ou embed de terceiros | planejada | Igor / produto, com curadoria do DevSquad | CUR-01; referência iBest não autoriza substituir conteúdo próprio ou reutilizar material; confirmar autoria, condições de uso e disponibilidade |
| CNT-01 | Preparar três módulos de cursos reais após pesquisa e curadoria | bloqueada | DevSquad / curadoria (previsto) | CUR-01/02; faltam seleção, títulos, curso(s) de destino, aulas e URLs verificadas; CA15; não depende somente de Igor fornecer URLs e não equivale a três cursos |
| CNT-02 | Cobrir seis trilhas com cursos reais | bloqueada | Igor / conteúdo | Meta original preservada; três módulos não a substituem; CA10 |
| PUB-01 | Garantir plataforma gratuita aberta sem login de alunos | planejada | devsquad-frontend (previsto) | CA13/LP07; sem cobrança ou pré-requisitos |
| ADM-01 | Escolher autenticação, persistência e publicação server-side | planejada | devsquad-architect (previsto) | ADR de implementação, custos, conta admin e contrato OpenAPI; Spec 007 |
| ADM-02 | Implementar serviço administrativo autorizado | planejada | devsquad-backend (previsto) | ADM-01; LP01/LP02/LP04/LP05/LP06 |
| ADM-03 | UI para criar/editar/ordenar/pré-visualizar/publicar learn paths | planejada | devsquad-frontend (previsto) | ADM-01/02; LP02/LP08 |
| ADM-04 | Exibir learn paths publicados com cursos independentes | planejada | devsquad-frontend (previsto) | CA14; LP03/LP04/LP07 |
| US-06 | QA de teclado, telas, catálogo, player, progresso e erros | planejada | devsquad-qa (previsto) | CA01–CA15 e LP01–LP08; sem execução funcional nesta revisão |
| US-07 | Validar publicação funcional e coletar feedback dos oito pilotos | planejada | devsquad-qa (previsto) / Igor | Deploy técnico não conclui conteúdo, admin ou aceite de negócio |
| REV-01 | Review final da implementação | planejada | devsquad-reviewer (previsto) | QA aprovado antes de considerar produto pronto |
| UX-01 | Definir identidade visual | planejada | Igor / devsquad-frontend (previsto) | Identidade ainda não definida |

As linhas de infraestrutura refletem execução da raiz e evidências em docs/publicacao-2026-11-14.md; este agente documental não executou GitHub/Vercel. As histórias abaixo conservam o detalhamento de aceite original, complementado por CA13–CA16 e LP01–LP08.

## Entrega documental atual

- [x] DOC-01 — Ler PRD.md e AGENTS.md e identificar escopo e restrições.
- [x] DOC-02 — Registrar backlog priorizado com critérios de aceite e pendências neste arquivo.
- [x] DOC-03 — Elaborar a revisão v1 de `specs/001-mvp-catalogo-player.md` com contrato de catálogo, navegação, progresso, erros e validação.
- [x] DOC-04 — Registrar decisão de stack em `docs/adrs/0001-frontend-estatico.md`; base solicitada: HTML, CSS e JavaScript vanilla. Framework depende de justificativa do arquiteto.
- [x] DOC-05 — Revisar consistência documental entre PRD, especificação, ADR e tarefas.

Revisão documental: fontes, nomes de arquivos, limites da fase 001 e critérios CA01–CA12 conferidos. Não equivale a QA funcional nem aceite do produto.

## Backlog da Spec 001

Todas as histórias têm prioridade P0 para o MVP. A ordem abaixo orienta execução; detalhes técnicos pertencem à especificação.

### US-01 — Consultar trilhas e cursos

Como profissional, quero descobrir cursos por trilha para encontrar conteúdo adequado ao meu perfil.

- [ ] Implementar home com carrosséis derivados do catálogo.
- Fonte: PRD §§3, 5 e 6.
- Dado um catálogo válido, quando abrir a home, então verei cursos agrupados nas respectivas trilhas.
- Dado um curso novo no catálogo, quando recarregar a home, então ele aparecerá sem alteração de código.
- Dado um catálogo vazio ou indisponível, quando abrir a home, então verei um estado compreensível, sem tela quebrada.

### US-02 — Explorar um curso

Como aluno, quero consultar módulos e aulas para entender a sequência do curso e selecionar uma aula.

- [ ] Implementar página de curso e seleção de aula.
- Fonte: PRD §§4 e 5.
- Dado um curso válido, quando abri-lo, então verei seus módulos e aulas na ordem editorial.
- Dada uma aula, quando selecioná-la, então verei título, descrição, duração e materiais complementares disponíveis.
- Dado um endereço de curso ou aula inexistente, quando acessá-lo, então verei uma mensagem e um caminho de volta ao catálogo.

### US-03 — Assistir a uma aula

Como aluno, quero reproduzir a aula na plataforma para acompanhar o curso.

- [ ] Implementar embed do YouTube, acesso à tela cheia e link alternativo.
- Fonte: PRD §§1, 4, 5 e 8.
- Dada uma aula com vídeo disponível, quando abri-la, então poderei iniciar a reprodução e acessar tela cheia pelos controles do player.
- Dado um embed indisponível, quando consultar a aula, então terei um link para abrir o vídeo no YouTube.
- Dada uma URL inválida no catálogo, quando ela for processada, então não será usada para incorporar conteúdo inseguro.

### US-04 — Registrar progresso local básico

Como aluno, quero marcar aulas como concluídas para acompanhar meu avanço no mesmo navegador.

- [ ] Implementar marcação e desmarcação manual de conclusão com persistência local.
- Fonte: PRD §5; delimitação da fase 002 em AGENTS.md.
- Dada uma aula, quando marcar sua conclusão e recarregar a página, então sua conclusão permanecerá no mesmo navegador e origem.
- Dada uma aula concluída, quando desfizer a marcação e recarregar, então ela permanecerá não concluída.
- Dado armazenamento bloqueado ou corrompido, quando usar o curso, então ainda poderei assistir e receberei indicação da limitação de persistência.
- Dado apenas um título alterado e identificadores preservados, quando recarregar, então o progresso não será perdido.
- Retomada no segundo exato e sincronização não fazem parte desta história.

### US-05 — Publicar conteúdo pelo catálogo

Como responsável editorial, quero adicionar cursos e trilhas por dados para publicar sem alterar código.

- [ ] Validar catálogo e documentar procedimento editorial.
- [ ] Fornecer conteúdo próprio real para as seis trilhas iniciais.
- Fonte: PRD §§3, 4, 6, 8 e 9.
- Dado um catálogo válido, quando adicionar uma trilha e seu curso, então ambos aparecerão sem mudança no código.
- Dado o conteúdo e os metadados prontos, quando um responsável adicionar um curso pelo procedimento documentado, então a operação editorial levará menos de 30 minutos; registrar tempo observado.
- Dada a versão candidata ao lançamento, quando conferir o catálogo, então haverá pelo menos um curso real em cada uma das seis trilhas do PRD.
- Dado um vídeo ainda não publicado ou sem confirmação de autoria, quando preparar o catálogo de produção, então sua publicação ficará pendente.

### US-06 — Usar a plataforma com acessibilidade e em diferentes telas

Como aluno, quero navegar por teclado e em telas pequenas para acessar os cursos no meu dispositivo.

- [ ] Validar navegação por teclado, foco, rótulos, iframe e layout responsivo.
- Fonte: PRD §5 e AGENTS.md, Qualidade e validação.
- Dada qualquer ação do fluxo home → curso → aula, quando navegar por teclado, então poderei acioná-la com foco visível.
- Dado o player, quando inspecionar seu nome acessível, então haverá um título que identifica a aula.
- Dadas telas pequenas e grandes, quando percorrer o fluxo, então texto, controles e player permanecerão utilizáveis sem sobreposição.

### US-07 — Acessar a versão publicada

Como cliente-piloto, quero acessar um endereço público para avaliar a experiência.

- [x] Registrar escolha de Vercel e endereço solicitado `https://aiflix.vercel.app` por Igor.
- [ ] Definir identidade visual.
- [ ] Publicar e validar assets, navegação direta e recarga no endereço final.
- [ ] Coletar feedback dos oito clientes-piloto e registrar resultados, sem presumir aprovação.
- Fonte: PRD §§5, 6 e 9.
- Dado o provedor escolhido, quando acessar a versão publicada e recarregar uma aula diretamente, então catálogo, navegação e player funcionarão.
- Dada a versão publicada, quando os oito clientes-piloto avaliarem o fluxo, então seus feedbacks e eventuais pendências serão registrados separadamente da validação técnica.

## Pendências e dependências

| ID | Pendência | Responsável pela decisão ou insumo | Impacto |
|---|---|---|---|
| P-01 | Pesquisa/curadoria de referências iBest, confirmação de canais e decisão sobre uso editorial ou embed; depois metadados e vídeos válidos | DevSquad / curadoria e Igor / produto | Bloqueia preparação dos três módulos; meta original de cobertura continua separada |
| P-02 | Liberar alias solicitado ou escolher endereço definitivo | Igor / root DevSecOps | Conta e publicação verificadas; somente aiflix.vercel.app bloqueado por alias_in_use |
| P-03 | Domínio e identidade visual | Igor | Bloqueia fechamento da apresentação de lançamento |
| P-04 | Coleta e registro do feedback dos oito pilotos | Igor / produto | Bloqueia comprovação da métrica de feedback |

## Fases futuras

- 002 — Evoluir progresso e continuação de aula; especificar antes de implementar.
- 003 — Busca e filtros.
- 004 — Landing por trilha e SEO.
- 005 — Contas e progresso em nuvem, com decisão de backend.
- 006 — Certificados e gamificação.
- 007 — Administração e learn paths; novo escopo priorizado, contrato em specs/007-admin-learn-paths.md.

## Evidências exigidas para conclusão do MVP

Registrar testes de lógica relevante, verificação manual do fluxo, estados de erro, persistência após recarga, acessibilidade, telas pequenas e grandes, teste no endereço publicado, catálogo real e tempo editorial observado. Resultados ainda não executados devem permanecer pendentes. Esta documentação não constitui evidência de implementação ou aceite dos pilotos.

## Ajuste da página inicial — 14/11/2026

- VIS-01 — Concluída por root: remover legenda redundante acima do título e CSS sem uso, após revisão do alerta `hero-eyebrow-chip`. Sem supressão do alerta. Validação: ausência da classe no HTML e CSS; atualização publicada via Git.

## Endereço alternativo — 14/11/2026

- INF-05 — Parcial, root / DevSecOps: alias `iaflix.vercel.app` criado e confirmado no projeto atual, apontando ao deployment `dpl_94H9FbLZ3xjoDKwhps8zyKxKAexU`. Acesso anônimo retorna HTTP 302 para login Vercel. Tentativa de adicionar como domínio permanente retornou HTTP 409 `owned-on-other-team`, apesar de o alias consultado apontar ao projeto correto. Publicação aberta e associação permanente pendentes de resolver essa inconsistência; não declarar URL pública funcional.

## Implementação autorizada — 14/11/2026

| ID | Pedido / tarefa | Status | Agente responsável / executor | Dependência e evidência |
|---|---|---|---|---|
| IMP-01 | Validar escopo e aceite dos primeiros cursos e administração | concluída | devsquad-po / scope | docs/aceite-implementacao.md |
| IMP-02 | Definir implementação concreta administrativa | concluída | devsquad-architect / architecture | ADR 0003 e contrato OpenAPI |
| IMP-03 | Implementar catálogo, aulas e progresso | concluída (técnica local) | devsquad-frontend / frontend | public/ e 7 testes Node; QA em andamento |
| IMP-04 | Implementar autorização, rascunhos e publicação compartilhada | concluída (código/testes locais); produção bloqueada | devsquad-backend / backend | IMP-02; configuração segura de produção |
| IMP-05 | QA funcional e segurança | concluída (escopo técnico local) | devsquad-qa / qa | IMP-03/04 |
| IMP-06 | Review final | concluída | devsquad-reviewer / review | docs/review-implementacao.md: APROVADO para público com admin fechado |

Conteúdo de terceiros aguarda decisão editorial consultada pela raiz; não confundir proposta de curadoria com conteúdo publicado.

- CUR-02 — Concluída por decisão explícita de Igor em 14/11/2026: “Sim, usar vídeos externos com autoria e links”. CUR-01/CNT-01 passam à seleção e verificação de vídeos gratuitos; autoria e link original serão exibidos no catálogo.

- INF-06 — Concluída por root / DevSecOps: repositório privado `igorferreira/aiflix-editorial` inicializado com snapshot validado de três cursos e um caminho, commit `ca2b6d1bea5f9507702632eca1a1233bccd6ca81`. Token de operador não reutilizado pelo aplicativo.
- ADM-CONFIG — Bloqueada: token fine-grained do repositório privado, senha/segredo administrativos e proteção durável de tentativas de login ainda precisam de provisionamento seguro pela raiz. Nenhum administrador está habilitado em produção.

## Resultado técnico desta implementação

QA APROVADO no escopo local: 18 testes Node, 32 verificações de browser e integração de handlers reais com armazenamento GitHub substituto isolado (quatro gravações). Review APROVADO para publicação do catálogo e administração fechada por configuração. Evidências: `docs/qa-implementacao.md` e `docs/review-implementacao.md`.

Três cursos curtos, três módulos e três aulas externas de Diogo Cortiz cadastrados com título, duração, autoria e links originais verificados pela raiz. A meta original de seis cursos/trilhas, reprodução real dos vídeos, fullscreen, auditoria completa de acessibilidade, medição editorial, persistência remota administrativa e aceite dos pilotos permanecem pendentes. Não marcar o produto inteiro como concluído.

## Refinamento visual solicitado — 14/11/2026

- VIS-02 — Implementada e QA aprovado, devsquad-frontend / frontend: Igor solicitou “O layout deve ser similar a netflix”. Aplicar experiência de streaming com fundo escuro, acento vermelho, destaque de curso real e CTA assistir, cartões 16:9 e carrosséis horizontais. Preservar acessibilidade e administração; não copiar marca ou assets Netflix, não inventar capas. QA de fluxos e larguras 320/768/1440 e review antes da publicação.

- INF-05 — Atualização concluída pela raiz: alias `https://iaflix.vercel.app` agora retorna HTTP 200 sem login Vercel, após desativar proteção de deployment do aplicativo público. O conflito anterior de associação permanente permanece como histórico; alias é apontado manualmente ao deployment escolhido. Isso não habilita nem substitui autenticação administrativa, que continua fechada sem configuração.

- VIS-02-QA — Concluída, devsquad-qa / qa: regressão final com 60 verificações browser em 320/768/1440. Capas reais carregadas em 16:9, CTA Assistir agora acionado por teclado abre primeira aula, carrosséis e fluxos anteriores aprovados. Backend inalterado; review visual final aprovado.

- VIS-02-REV — Concluída, devsquad-reviewer / review_streaming: APROVADO sem bloqueantes para publicar catálogo com administração fechada. Relatório `docs/review-layout-streaming.md`; backend inalterado.

## Resultado de publicação — cursos e layout de streaming

- DEP-02 — Concluída por root / DevSecOps: aplicação commit `fcf1363`, deployment `dpl_9NrpCH92SS9UgXoK22goEuxwo2ed` READY em https://iaflix.vercel.app. HTTP200 para frontend, catálogo, script e capa; smoke real confirmou CTA, iframe esperado e conclusão persistente. Evidência: docs/publicacao-2026-11-14.md.
- ADM-PROD — Bloqueada por configuração externa; root / DevSecOps aguarda token restrito por cartão seguro, credenciais administrativas e proteção durável de login. API503 confirmada, sem simular gravação. Código local aprovado não comprova administração ativa na produção.
- CNT-PLAYBACK — Planejada para devsquad-qa: validar reprodução e fullscreen reais das três aulas. Metadados, URLs e duração foram confirmados; não declarar reprodução validada apenas pelo iframe.

- VIS-03 — Concluída por root: revisão dos três alertas impeccable em styles.css; removidas bordas decorativas de avisos, erros e capa fallback. Texto, contraste de fundo, semântica de erro e foco preservados. Nenhuma supressão.

## Revisão de camadas e manutenção — 14/11/2026

| ID | Pedido / tarefa | Status | Agente responsável / executor | Dependência e evidência |
|---|---|---|---|---|
| MAN-01 | Analisar fronteiras de UI, aplicação, transporte e domínio | concluída | devsquad-architect / architecture | Código atual; preservar contratos e aparência |
| MAN-02 | Refatorar apenas fronteiras com acoplamento comprovado | concluída | devsquad-lead / review_layers_maintenance | MAN-01; sem framework ou abstrações genéricas |
| MAN-03 | QA de regressão após refactor | concluída | devsquad-qa / qa | Catálogo, rotas, progresso, admin e falhas |
| MAN-04 | Review final de manutenção | concluída | devsquad-reviewer / review | MAN-03 aprovado; publicação pela raiz |

Aceite: comportamento público e administrativo preservado; HTTP administrativo e renderização separados do bootstrap quando justificado; contratos e gate seguro503 mantidos; nenhuma dependência de produção nova; testes e análise registrados em docs/revisao-camadas.md.

Resultado MAN-01–04: arquitetura revisada, extração frontend concluída, QA APROVADO (19 testes Node,60 verificações browser,4 gravações integração com GitHub substituto), review APROVADO. Evidências: docs/revisao-camadas.md, docs/qa-camadas.md e docs/review-camadas.md. Publicação desta revisão fica com root; não confundir testes locais com administração remota ativa.

- MAN-05 — Concluída por root / DevSecOps: revisão publicada em https://iaflix.vercel.app, commit `3a1f82e`, deployment `dpl_6bebpRptCwxCpYueZbpHeeY35D1H` READY. Smoke remoto confirmou curso/player, novos módulos HTTP200, admin503 esperado e zero erros JavaScript. Evidência: docs/revisao-camadas.md. Credenciais administrativas continuam pendentes.

## Cursos por assunto e histórico YouTube

- TOP-01 — Concluída (estrutura) por root: área “Assuntos de IA em foco”, cursos Harness, Gerência de contexto, Memória e Agentes, independentes, com estado explícito de preparação até receber vídeos reais.
- TOP-02 — Retomada por pedido explícito em 23/11/2026; aguardando acesso autenticado; agente youtube_history_curator concluiu diagnóstico: buscar vídeos assistidos na conta de Igor. Preview indisponível (`available:false`), runtime de navegador retornou `No browser is available` e lista de navegadores vazia. Não houve acesso ao histórico nem seleção de vídeos assistidos. Aguardando navegador conectado ou links fornecidos pelo usuário.
- TOP-03 — Concluída por root / curadoria em 24/11/2026: validados autoria, URL, duração real e tema de 24 vídeos assistidos dos dez YouTubers indicados; associados aos cursos `harness` (8 aulas), `gerencia-contexto` (5 aulas), `memoria-ia` (2 aulas) e `agentes-ia` (9 aulas), removendo o estado `preparing`, atualizando as quatro capas PNG/JPEG e regenerando as páginas `/cursos/<id>/`.

Validação TOP-01: 20 testes Node passaram; sintaxe do app conferida; deployment `dpl_Dc1w7YDcmmTMDu2eJgpq7DtK8JV2` READY (commit `5f95acb`), alias https://iaflix.vercel.app atualizado. Catálogo remoto HTTP200 confirmou quatro cursos em preparação e preservou os três cursos com aulas. Sem navegador conectado, verificação visual e leitura do histórico permanecem pendentes.

## UX, capas e compartilhamento — 15/11/2026

- SHARE-01 — Concluída por course_sharing: sete páginas HTML por curso com URLs próprias sem hash, canonical, Open Graph/Twitter Card e estado editorial real. Evidência: scripts/generate-course-pages.mjs e public/cursos/.
- SHARE-02 — Concluída por course_sharing: helper de link direto e compositor WhatsApp; integração na UI pela agente UX. Não envia mensagens.
- SHARE-03 — Concluída por course_sharing: build Vercel regenera páginas do catálogo e servidor local resolve diretórios index.html, preservando isolamento de public. Testes de compartilhamento e segurança: 24 testes Node aprovados.
- SHARE-04 — Planejada para root / QA: verificar PNG1200x630 finais, respostas públicas das sete páginas/imagens e metadados na publicação. Prévia real e cache do WhatsApp ainda não conferidos.
- UX-REVIEW — Em andamento por ux_brand_covers: revisão de layout, logo e controles de compartilhamento, conforme pedido de Igor.
- COURSE-COVERS — Em andamento por root: capas próprias dos sete cursos, sem afirmar aulas publicadas nos cursos em preparação.

Histórico do YouTube: trabalho mantido no backlog a pedido explícito de Igor. Não buscar vídeos ou credenciais nesta entrega de UX/compartilhamento.

## Fechamento de UX e capas

- UX-CAPAS — Concluída por root: sete ilustrações originais geradas com imagegen, composição tipográfica e marca exportadas em PNG1200x630, uma para cada curso. Cursos sem aulas mostram “Em preparação”. Catálogo usa todas as novas capas; imagens originais dos vídeos foram preservadas.
- UX-VALIDACAO — Concluída por agente UX e reviewer: 56 verificações de UX/browser, 25 testes Node finais e review aprovado sem bloqueantes. Ver docs/ux-revisao.md e docs/review-ux-sharing.md. Compartilhamento apenas abre compositor; não envia mensagem. Prévia/cache reais do WhatsApp não testados.

- SHARE-PROD — Concluída por root / DevSecOps: sete links diretos e sete PNG1200x630 publicados, deployment `dpl_8Vv1L2SvRzgmMk643Jv8KcXvhVRy` READY, alias https://iaflix.vercel.app. HTTP200, MIME, dimensões reais e metadados conferidos; crawler simulado recebeu OG estático no alias. Evidência docs/compartilhamento.md. Sem envio de WhatsApp ou confirmação de cache no app real.

## Correção de marca e primeira página — 15/11/2026

- BRAND-01 — Concluída (código e assets) por root e agente UX: auditar texto público, logo, capas, catálogo, páginas sociais, títulos e testes para marca oficial IAFLIX; manter nomes reais de recursos e compatibilidade de armazenamento.
- HOME-01 — Concluída (correção local) por agente UX: corrigir outline inicial no h1 e composição desproporcional do destaque. Evidência remota390x844: h1 com outline3px; hero547px; catálogo inicia992px. Validar desktop e mobile com screenshots e medidas.

QA/review da marca e home aprovados: 26 testes Node, 74 verificações de regressão e 43 específicas de marca/layout/navegação. Novo review após correção de scroll: docs/review-iaflix-brand-layout-final.md. Publicação e smoke remoto sob responsabilidade da raiz.

- BRAND-HOME-PROD — Concluída por root / DevSecOps e UX: correção publicada em https://iaflix.vercel.app, deployment `dpl_4fgiPmT3TSxrGe1i3JxrmmvumQ9b` READY. Navegador integrado confirmou marca IAFLIX e título sem borda em desktop/mobile; sete páginas sociais200 com marca correta. Evidência docs/ux-correcao-iaflix.md. Prévia/cache reais do WhatsApp permanecem não verificados.

- UX-ADMIN-LINK — Concluída (código) por root / DevSquad: retirar Administração do menu principal e manter link discreto no rodapé da home e das páginas compartilháveis, com contraste e foco de teclado preservados. Verificação de HTML e build; autenticação não alterada. Publicação pela raiz.

- THUMB-LOAD-01 — Concluída (código) por root: as sete capas públicas retornaram200, MIME PNG e hash igual ao local. No navegador, imagens lazy do catálogo estavam pendentes antes de rolar e apareceram após rolagem. Primeira lista agora carrega capas imediatamente; demais trilhas mantêm lazy. Teste tests/qa-thumbnails.mjs aprovou sete imagens1200x630 carregadas sem rolagem em390 e1440px. Publicação e conferência final pela raiz; prévia dentro do WhatsApp não validada.

THUMB-LOAD-01 publicada: commit4fab66a, deployment `dpl_6Gd5KvrDKNx9VyfciniLirfFXd2d` READY, alias https://iaflix.vercel.app. Navegador integrado remoto confirmou as sete capas complete=true, naturalWidth1200 e loading=eager com scrollY0, antes de rolar. 26 testes Node e teste específico390/1440px aprovados. Aba de inspeção fechada. Prévia dentro do WhatsApp permanece não validada.

- WA-PREVIEW-01 — Concluída (código) por root: relato confirmado como prévia do WhatsApp. Home semog:image e setePNG acima600KB incompatíveis com guia oficial. Adicionados OGhome e oitoJPEGsociais1200x630 (65–103KB), mantendoPNGsite. Build e27testes passaram; publicação pela raiz. Link exato solicitado para reproduzir no cliente; nenhuma mensagem enviada. Evidência docs/compartilhamento.md.

WA-PREVIEW-01 publicada e validada tecnicamente por root: deployment `dpl_8paeLpzDNWfSks53ggNk8Xe4Q7ec` READY, home+sete cursos e JPEGsHTTP200 via user-agent WhatsApp, arquivos abaixo600KB e1200x630. Fonte oficial e evidências em docs/compartilhamento.md. Pendente somente confirmar prévia no cliente WhatsApp usando o link exato; não declarar esse aceite como concluído.

## Revisão de instalação no celular — 16/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| PWA-01 | Revisar se PWA está ativo e permite instalação no celular | Concluída: configuração PWA ausente | root / DevSquad (executado) | Nenhuma | docs/revisao-pwa-2026-11-16.md; home sem manifest; endpoints manifest e sw retornam 404 |
| PWA-02 | Configurar instalação PWA e validar abertura no celular | Publicado e validado por HTTP; 29 testes aprovados; aceite físico pendente | root (executou implementação e testes) | Aparelhos Android/iOS para aceite final | ADR 0004; commit d8ba030; deployment dpl_HM1c7ZeTbsqtn6g14jtgYXuBxx9o READY; https://iaflix.vercel.app |

Retomada TOP-02 em 23/11/2026: Igor autorizou consultar os dois perfis YouTube indicados e usar vídeos dos criadores de IA mais assistidos. Verificar autenticação real por perfil; medir frequência apenas no histórico acessível, com janela e limites explícitos. Publicar somente metadados editoriais dos vídeos e atribuição; não publicar endereços pessoais, histórico bruto nem credenciais no repositório público. TOP-03 depende de seleção verificável.

Diagnóstico TOP-02 — 23/11/2026: agente youtube_history_curator não conseguiu consultar nenhum dos perfis. T3 preview bloqueado por AppArmor; alternativa chrome:control-chrome retornou `No browser is available` e `agent.browsers.list()` retornou `[]`. Nenhum histórico lido, criador contabilizado ou vídeo selecionado. Dependência: navegador autenticado conectado ou exportação somente do histórico YouTube de cada conta. Não houve mudança no host, credenciais ou catálogo.

## Indicações de YouTubers — 23/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| YT-01 | Criar seção de indicações e incluir @ronnaldhawk | Publicado; 30 testes aprovados; HTTP remoto validado | root (executou) | Nenhuma; URL fornecida diretamente por Igor | specs/001-youtubers-indicados-v1.md; commit 8ed3d54; deployment dpl_5w5vRLjnk6A3e5hiRc6kJjzQ2dL4 READY |
| YT-02 | Selecionar vídeos dos canais indicados por tema para cursos de IA | Publicado; 24 aulas em 7 módulos nos 4 cursos temáticos; build e testes aprovados | root / curadoria (executou) | YT-RANK-03 e confirmação de título, duração, oEmbed e assunto dos vídeos | Commit 8cb9a0f; https://iaflix.vercel.app alias atualizado; catálogo, 4 páginas /cursos/<id>/ e capas PNG/JPEG verificados via HTTP 200 |

Tentativa de conexão nesta rodada: preview_open continua bloqueado por AppArmor; Chrome retorna `Browser is not available: chrome`. Orientado setup específico do navegador T3, sem desativar AppArmor globalmente. Nenhum histórico foi acessado.

YT-01 — Smoke em https://iaflix.vercel.app: catálogo, app.js e manifest HTTP 200; canal @ronnaldhawk presente nos dados públicos e seção incluída no frontend. Sem inspeção visual nesta rodada devido ao bloqueio do navegador. Sem novos vídeos publicados ou histórico pessoal acessado.

TOP-02 — Investigação de integração em 23/11: setup AppArmor liberou o navegador T3, mas login Google foi recusado nele. Extensão Chrome permanece sem conexão nesta sessão. Pesquisa e alternativa Playwright MCP em modo extensão registradas em ~/MEGA/T3-Code-Setup/NAVEGADOR-E-DESKTOP-2026-11-23.md; instalação e prova funcional pendentes. Não houve leitura de histórico privado.

## Ranking de criadores de IA — 23/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| YT-RANK-01 | Contar ocorrências de criadores de IA no histórico autorizado | Concluído para a primeira conta; segunda adiada por Igor | root (executou) | Janela de 90 dias aprovada | Coleta até ultrapassar 26/08/2026; duplicata descartada; relatório pessoal local |
| YT-RANK-02 | Registrar ranking e método em Markdown no projeto | Concluído; arquivo pessoal local ignorado pelo Git | root (executou) | YT-RANK-01; cobertura e limites documentados | docs/ranking-youtubers-ia.md; dados brutos fora da publicação |
| YT-RANK-03 | Publicar os dez primeiros como YouTubers indicados | Publicado; build e 30 testes aprovados | root (executou) | YT-RANK-02; URLs originais verificadas | Commit e0682cc; deployment dpl_DV8v8CBP2KMcu5asqSrfwnAGQ1qY READY; https://iaflix.vercel.app; catálogo remoto conferido com dez canais |
| YT-RANK-04 | Consultar a segunda conta e recalcular o ranking | Backlog: adiado explicitamente por Igor | root / curadoria (planejado; sem agente executando) | Retomada por Igor e conexão da aba correta | Pedido: “Esquece isso de coletar na segunda por enquanto” |

Não contar recomendações da home ou vídeos relacionados como assistidos. Contagens da interface representam ocorrências visíveis no histórico, não tempo assistido ou total irrestrito de reproduções. Dados brutos e endereços pessoais permanecem fora do repositório público.

YT-RANK-01 — Atualização técnica: nova conexão IAFLIX ranking autorizada pelo usuário retornou somente a home do YouTube. Navegação direta com waitUntil domcontentloaded e timeout 20s retornou `page.goto: Target page, context or browser has been closed`; isClosed=true. Sem entradas do histórico lidas, sem contagens e sem alteração dos dez indicados. A Microsoft documenta conflitos de debugger com frames de outras extensões (https://github.com/microsoft/playwright/issues/43230); isso é hipótese para este host, ainda não causa comprovada.


YT-RANK — Estado atual: a conexão da primeira conta permitiu leitura real do histórico. Os registros técnicos anteriores descrevem tentativas históricas, superadas para essa conta. A tentativa de segunda coleta duplicou registros existentes e foi descartada. A segunda conta está no backlog por decisão explícita; não participa desta publicação.

## Atribuição de YouTubers nos vídeos (SDD) — 25/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| ATTR-01 | Especificar no SDD a exibição obrigatória do YouTuber/dono do vídeo no rodapé do player e menções em listas | Concluída | devsquad-po (executou) | Nenhuma; solicitação de Igor em 25/11/2026 | specs/001-atribuicao-dono-do-video-v1.md |
| ATTR-02 | Atualizar contrato de validação e catálogo com campos de autoria por aula (`author`, `authorUrl`, `creatorId`) | Concluída | devsquad-architect / curadoria (executou) | ATTR-01 aprovada | public/assets/js/catalog.js e public/data/catalog.json (todas as 27 aulas enriquecidas com canal e links) |
| ATTR-03 | Implementar rodapé no player de aula e etiqueta pequena do criador nas listas de aulas e destaques | Concluída | devsquad-frontend (executou) | ATTR-02 | public/assets/js/app.js e public/styles.css (.video-footer-attribution, .lesson-owner e .featured-lesson-info) |
| ATTR-04 | QA funcional, de acessibilidade e regressão visual da atribuição | Concluída | devsquad-qa (executou) | ATTR-03 | 32 testes Node (npm test) e suites Playwright (qa-browser, qa-iaflix-layout, qa-admin-integration) aprovadas |

## Expansão de curadoria: mínimo de 10 vídeos por assunto (SDD) — 25/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| EXP-01 | Especificar no SDD a expansão para pelo menos 10 aulas por assunto buscando vídeos nos 10 YouTubers indicados | Concluída | devsquad-po (executou) | Nenhuma; solicitação de Igor em 25/11/2026 | specs/001-expansao-curadoria-dez-aulas-v1.md; commit 457b72b |
| EXP-02 | Buscar e verificar vídeos públicos diretamente nos 10 canais indicados para atingir ≥ 10 aulas em Harness, Gerência de contexto, Memória e Agentes | Concluída | devsquad-curator (executou) | EXP-01 aprovada por Igor ("1") | 1.396 vídeos públicos mapeados nos 10 canais; 24 novas aulas verificadas (oEmbed, playabilityStatus=OK, embed=true, duração real e título original pt-BR; 2 vídeos restritos a membros descartados) |
| EXP-03 | Organizar módulos e atualizar `public/data/catalog.json` preservando os 24 IDs existentes e atribuindo `author`, `authorUrl` e `creatorId` | Concluída | devsquad-curator / devsquad-architect (executou) | EXP-02 | public/data/catalog.json com 12 aulas em cada um dos 4 assuntos (48 aulas temáticas em 12 módulos, 51 vídeos únicos no catálogo, todos os 24 IDs prévios preservados) |
| EXP-04 | Regenerar páginas estáticas (`npm run build`) e validar contrato, unicidade e QA (`npm test` + Playwright) | Concluída | devsquad-qa (executou) | EXP-03 | npm run build (7 páginas); 33 testes Node aprovados (tests/frontend.test.mjs com gate de ≥10 aulas e unicidade); qa-browser (74 checks), qa-iaflix-layout (43 checks), qa-admin-integration e verificação DOM dos 4 cursos (12 aulas + rodapé + atribuições) |
| EXP-05 | Revisão final, sync Git/GitHub e publicação em produção (`https://iaflix.vercel.app`) | Concluída | devsquad-reviewer / root (executou) | EXP-04 | Commit c1e0c00 em origin/main; deployment https://aiflix-kttu0tabg-isfconsult.vercel.app READY; alias https://iaflix.vercel.app atualizado; /api/catalog e /data/catalog.json verificados com 12 aulas em cada um dos 4 assuntos |

## Rodapé informativo e explicação de progresso local (`localStorage`) — 25/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| FTR-01 | Especificar no SDD o rodapé informativo com links e explicação sobre o controle de aulas via `localStorage` | Concluída | devsquad-po (executou) | Nenhuma; solicitação de Igor em 25/11/2026 | specs/001-rodape-informativo-progresso-local-v1.md |
| FTR-02 | Implementar rodapé estruturado em colunas, link explicativo, rota `#/como-funciona-progresso` e atalho discreto na nota do player | Concluída | devsquad-frontend (planejado); executado por root inline | FTR-01 aprovada | public/index.html, public/styles.css, public/assets/js/catalog.js, public/assets/js/app.js, scripts/generate-course-pages.mjs (rodapé das páginas estáticas); `npm test` 34/34; `npm run build` com 7 páginas |
| FTR-03 | Validar rota, acessibilidade, layout responsivo (320px a 1920px) e regressões via `npm test` e Playwright | Concluída | devsquad-qa (planejado); executado por root inline | FTR-02 | tests/frontend.test.mjs (rota nova); qa-iaflix-layout sem overflow em 320–1920px; qa-browser 74/74 PASS; qa-thumbnails OK; check ad hoc de rodapé, rota e atalho da aula em 320/390/768/1440px sem erro de página |
| FTR-04 | Revisão final, sync Git/GitHub e publicação em produção (`https://iaflix.vercel.app`) | Concluída (produção em aiflix-topaz-nine) | devsquad-reviewer / root (planejado); executado por root | FTR-03 | Commit `ba0a697` em `main`; deploy `dpl_AkpZzjBECJaa5995dgEPFkQD4CxF` READY e aliasado em https://aiflix-topaz-nine.vercel.app; check de produção 320/390/768/1440px e atalho da aula OK. `https://iaflix.vercel.app` segue bloqueado (alias_in_use, INF-04) |



## Cursos de LangChain, LangGraph e LangSmith — 30/11/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| LANG-01 | Escrever uma história de usuário para três cursos independentes | Concluída | devsquad-po (redigiu); root (registrou) | Pedido de Igor e PRD | [Spec 001 v1](specs/001-cursos-langchain-langgraph-langsmith-v1.md) |
| LANG-02 | Coordenar a entrega dos três cursos independentes no IAFLIX | Concluída localmente | devsquad-lead (executou) | LANG-01 | LANG-03 a LANG-09. QA e revisão aprovados |
| LANG-03 | Definir contrato de cadastro dos três cursos | Análise concluída | devsquad-architect (executou) | LANG-01 | Usar `public/data/catalog.json` com IDs estáveis propostos `langchain`, `langgraph` e `langsmith`. Vincular a `tracks[id=devs].courseIds` e preservar os demais vínculos. Preencher objetivo, módulos, aulas e autoria conforme o validador existente |
| LANG-04 | Curar aulas de LangChain | Concluída | devsquad-architect (executou a curadoria) | LANG-01 | Dois vídeos públicos e incorporáveis, VakUALskhyc e vzJOAnwIokM |
| LANG-05 | Curar aulas de LangGraph | Concluída | Agente de curadoria (executou) | LANG-01 | Três vídeos públicos e incorporáveis, 4iYOJ6gyQV4, 5xS_u8u5NQw e jbDkfh7XYFA |
| LANG-06 | Curar aulas de LangSmith | Concluída | Agente de curadoria (executou) | LANG-01 | Três vídeos públicos e incorporáveis, KPcEhLoh-Wc, eOGuaxHR2sI e TyxwaLr89V4 |
| LANG-07 | Cadastrar os cursos e vincular à trilha IA para Devs | Concluída localmente | devsquad-frontend (executou) | LANG-03 e curadoria verificada do curso correspondente (LANG-04, LANG-05 ou LANG-06) | Catálogo válido, três cursos, seis módulos, oito aulas e seis capas. Build local gerou 10 páginas |
| LANG-08 | Validar os critérios de aceite | Aprovada localmente | devsquad-qa (executou) | LANG-07 | 34/34 testes, 123/123 verificações de navegador, 10 capas em 390 e 1440 px. Confirmados cards, acesso direto, autoria e fallback. Reprodução real 8/8 no Chrome a 1440 × 900, com avanço de mais de um segundo por vídeo |
| LANG-09 | Revisar cadastro e evidências de QA | Aprovada localmente | devsquad-reviewer (executou) | LANG-08 | Catálogo válido, entradas anteriores idênticas às do checkout externo, seis capas 1200 × 630 e 34/34 testes |

Em 01/12/2026, a curadoria confirmou título, autoria, duração e link original dos oito vídeos, além de `playabilityStatus=OK` e `playableInEmbed=true` nas páginas públicas do YouTube. Sete aulas estão em inglês e uma em português do Brasil. Os metadados completos constam em `public/data/catalog.json`. A evidência do YouTube confirma a elegibilidade de incorporação. QA confirmou reprodução no IAFLIX local. O Tech Lead também verificou e incluiu o guia independente da oficina de LangGraph após a revisão. O guia cita o vídeo original e os 34 testes passaram após a inclusão. Publicação não executada.

## Responsividade das capas de curso — 23/12/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| IMG-RESP-01 | Preservar a imagem completa nos cartões e nas páginas internas em celular, tablet e desktop | Concluída localmente | devsquad-lead (executou) | Capas existentes de 1200 × 630 | `public/styles.css` mantém 1200:630 e ajusta a capa ao espaço disponível. `tests/qa-thumbnails.mjs` passou em Chrome a 390, 768 e 1440 px nos 11 cartões e nas duas rotas de cada curso. Build gerou 11 páginas. |

## Contraste e leitura do catálogo — 23/12/2026

| ID | Requisito | Status | Agente responsável | Dependência | Evidência |
|---|---|---|---|---|---|
| IMG-RESP-02 | Auditar contraste, leitura, imagens e foco em celular, tablet e desktop | Concluída localmente | devsquad-lead (executou) | IMG-RESP-01 | Preview do Chromium a 390, 768 e 1440 px. Por largura, 105 rotas verificadas, incluindo home, 11 cursos internos, 11 páginas compartilháveis e 82 aulas. Menor contraste medido de 5,66:1 em texto normal e 15,83:1 em texto grande. Botão primário em hover com 4,61:1 a partir dos valores CSS. Foco com contorno visível nos links, botões e controles de expansão avaliados. |

O texto a 200% reproduziu overflow de 21 px na página compartilhável de Harness a 390 px. A quebra de palavras no CSS eliminou o problema, e as 315 verificações de rota e largura passaram com os tamanhos de fonte duplicados. Os resumos da home mantêm sua apresentação compacta e apontam para páginas completas. O escopo visual é o conteúdo do IAFLIX na página principal, incluindo a moldura do player. O conteúdo dentro do iframe externo pertence ao YouTube.


### Publicação da auditoria — 23/12/2026

IMG-RESP-01 e auditoria de contraste/textos publicadas por root. Commit `3000759`, deployment `dpl_8nDiczmXscRWqZQnWUEkfamw2pGC` READY e alias `https://iaflix.vercel.app` atualizado. CSS remoto idêntico ao local, 11 páginas e 11 imagens sociais HTTP 200; caso de fonte ampliada confirmado nas três larguras. Evidência: `docs/evidencias/auditoria-layout-2026-12-23/README.md`.

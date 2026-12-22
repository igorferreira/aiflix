# Curadoria FDE — v1 — 22/12/2026

Estado: validado localmente em 22/12/2026; publicação autorizada posteriormente por Igor, conforme ADR 0007. As 16 aulas iniciaram reprodução no player IAFLIX, com avanço de tempo observado. Evidências separadas de metadados, reprodução e interface acompanham este material.

Um cliente pede um chatbot. Como saber se essa é a solução certa? Acompanhe o trabalho de um FDE, da primeira conversa com a equipe até a decisão de ampliar um piloto de IA. Aprenda a integrar sistemas, medir resultados e preparar o cliente para operar a solução.

 Nível sugerido: Intermediário. Conhecimento básico de APIs REST, JSON e programação ajuda a acompanhar o projeto. Resultado esperado: demonstrar uma solução para um problema do cliente, defender escolhas técnicas com evidências e recomendar se o piloto deve avançar. Revisões opcionais: Agentes, LangChain, LangGraph e LangSmith. Acesso livre, sem conclusão prévia.

## Projeto do aluno

Uma loja fictícia recebe muitos chamados “Cadê meu pedido?”. A diretoria pede um chatbot. Investigue com a operação onde há perda de tempo. Teste um copiloto que consulta a API simulada de pedidos, recupera a política de entrega e sugere uma resposta para revisão do atendente. Use exclusivamente dados sintéticos. Consulte somente pedidos autorizados. Se faltar informação, encaminhe para análise. Nunca envie mensagens nem altere pedidos. O exercício não foi implementado no IAFLIX.

Alternativa gratuita do exercício: use JSON sintético, API simulada e respostas pré-definidas identificadas como simulação; registre os passos em arquivo local. A simulação testa o fluxo, não a qualidade de um modelo real. Se optar por modelo local, use os recursos disponíveis no seu computador; nenhum serviço pago é obrigatório.

## Critério didático

Metas: pelo menos 18 acertos em 20 casos; nenhuma exposição indevida nem promessa de entrega inventada; redução de 20% no tempo mediano de atendimento em casos comparáveis. Uma falha crítica impede expansão. Os 20 casos são didáticos e insuficientes para implantação real. Sem medição suficiente, registre o que falta testar. Diferencie metas, simulações e resultados observados. Nenhuma meta bloqueia o progresso no IAFLIX. Compare os mesmos tipos de atendimento antes/depois, incluindo revisão humana; não confunda latência do modelo com tempo de atendimento. Custo desconhecido deve ficar como não medido, não como zero.

## Programa e atividades

### 1. O trabalho de um FDE

Liste as decisões que cabem ao FDE, ao responsável pelo atendimento e à equipe de tecnologia da loja. Escreva três perguntas que precisam de resposta antes de escolher a solução.

### 2. Entrevistas e escolha do problema

Peça ao atendente que reconstrua o último chamado de entrega atrasada. Mapeie as consultas, as decisões e o tempo gasto. Escolha um gargalo, uma métrica inicial e uma meta para o piloto.

### 3. Arquitetura e contrato de integração

Compare uma consulta simples de status com uma resposta assistida por IA. Justifique onde o modelo agrega valor. Especifique a entrada, a resposta e os erros de GET /pedidos/{id}, incluindo acesso negado e serviço indisponível.

### 4. Protótipo com documentos e ferramentas

Monte um exemplo funcional que consulta o pedido e recupera a regra de entrega aplicável. A resposta deve distinguir o status obtido na API da orientação encontrada na política da loja. Teste um pedido sem previsão de entrega.

### 5. Permissões e revisão humana

Defina o que o copiloto pode consultar e o que exige decisão do atendente. Demonstre como impedir a leitura de um pedido de outro cliente e como revisar uma sugestão incorreta.

### 6. Avaliação e diagnóstico de falhas

Crie 20 casos sintéticos com resultado esperado: 10 pedidos comuns, 4 sem previsão, 3 sem autorização e 3 com falha da API. Registre acertos, tempo de resposta, custo quando mensurável e motivo dos erros. Identifique se a falha veio da integração, da busca nos documentos ou do modelo.

### 7. Implantação gradual e adoção

Planeje um piloto com um grupo de atendentes. Defina treinamento, suporte, coleta de feedback, responsável pela operação e condições de interrupção. Meça a adoção pela proporção de atendimentos elegíveis em que o copiloto foi usado.

### 8. Demonstração, decisão e entrega ao cliente

Prepare uma demonstração de cinco minutos. Mostre o fluxo anterior, um atendimento bem-sucedido e uma exceção. Compare resultados, recomende ampliar, ajustar ou interromper o piloto e entregue um guia curto de operação. Registre uma melhoria reutilizável para a equipe de produto.

## Fontes e evidências

As URLs não acompanharam o pedido; os candidatos foram localizados por canal e competência. Todos os títulos originais, canais e durações abaixo foram lidos na resposta do player das páginas públicas /watch, em perfil anônimo. Duração usa videoDetails.lengthSeconds; o rótulo visual pode arredondar um segundo. Descrições e capítulos fundamentaram a seleção; não houve revisão integral das transcrições. Não se presume licença para copiar vídeos.

| Módulo | Aula | Título original | Canal | Link direto | Idioma original | Duração confirmada | Reprodução IAFLIX |
|---|---|---|---|---|---|---|---|
| 1 | 1 | What is a Forward-Deployed Engineer? &#124; FDEs Explained | McKinsey & Company | https://www.youtube.com/watch?v=g0xspPbCUDw | Inglês | 00:17:39 | Confirmada; início e avanço de tempo |
| 1 | 2 | A Day in the Life of a Forward Deployed Engineer | Analytics Vidhya | https://www.youtube.com/watch?v=Kk3Vj0zP_OA | Inglês | 00:06:54 | Confirmada; início e avanço de tempo |
| 2 | 3 | COMO FAZER ENTREVISTAS COM USUÁRIOS? DESIGN - BATE PAPO COM O DESIGNER ANDRÉ MARTINS - ENTREVISTA | uidesign | https://www.youtube.com/watch?v=4XVnu-bdvQw | Português (variante não declarada nos metadados) | 00:42:05 | Confirmada; início e avanço de tempo |
| 2 | 4 | IA sem estratégia é só hype: como usar GenAI para gerar valor real em produtos e negócios - TDC 2026 | Mova Negócios | https://www.youtube.com/watch?v=maVrep-fpMg | Português (variante não declarada nos metadados) | 00:44:53 | Confirmada; início e avanço de tempo |
| 3 | 5 | N8N + IA: Estamos todos usando agentes de IA de forma errada - Agentes de IA versus Workflows com IA | @odeusdaia | https://www.youtube.com/watch?v=j84wN0zS8PE | Português (variante não declarada nos metadados) | 00:15:45 | Confirmada; início e avanço de tempo |
| 3 | 6 | API-first: escreva sua API antes de iniciar o desenvolvimento | Bernardo Lobato | bernas_dev | https://www.youtube.com/watch?v=jDcdffDtVbU | Português (variante não declarada nos metadados) | 00:20:27 | Confirmada; início e avanço de tempo |
| 4 | 7 | Aula Completaça de Agentes RAG com tudo o que você precisa | Hashtag Programação | https://www.youtube.com/watch?v=XqG3RN6VzDw | Português brasileiro | 01:56:32 | Confirmada; início e avanço de tempo |
| 4 | 8 | Fully local tool calling with Ollama | LangChain | https://www.youtube.com/watch?v=Nfk99Fz8H9k | Inglês | 00:12:40 | Confirmada; início e avanço de tempo |
| 5 | 9 | Masterclass Criar agentes de IA: segurança, governança e objetivos | MATH | https://www.youtube.com/watch?v=JnYtqSYODgY | Português (variante não declarada nos metadados) | 01:10:32 | Confirmada; início e avanço de tempo |
| 5 | 10 | Add a Human-in-the-Loop to Your LangChain Agent (Next.js + TypeScript Tutorial) | LangChain | https://www.youtube.com/watch?v=tdOeUVERukA | Inglês | 00:07:30 | Confirmada; início e avanço de tempo |
| 6 | 11 | AI Evaluations Clearly Explained in 50 Minutes (Real Example) &#124; Hamel Husain | Peter Yang | https://www.youtube.com/watch?v=uiza7wp1KrE | Inglês | 00:52:30 | Confirmada; início e avanço de tempo |
| 6 | 12 | Agent Observability Deep Dive Demo &#124; Grafana Cloud | Grafana | https://www.youtube.com/watch?v=rb7i8M8H3IY | Inglês | 00:09:27 | Confirmada; início e avanço de tempo |
| 7 | 13 | COMO FAZER DEPLOY DO JEITO CERTO &#124; CI/CD &#124; RACOELHO | Rafael Coelho | https://www.youtube.com/watch?v=ZpSLWDIoyp4 | Português (variante não declarada nos metadados) | 00:10:11 | Confirmada; início e avanço de tempo |
| 7 | 14 | FIAP Meetup #103 - Gerenciamento de Mudanças para projetos de adoção de IA | FIAP | https://www.youtube.com/watch?v=lrFAeuukbwc | Português (variante não declarada nos metadados) | 01:42:13 | Confirmada; início e avanço de tempo |
| 8 | 15 | How to demo your software work | Software Journal | https://www.youtube.com/watch?v=CGIdtLWA8GA | Inglês | 00:04:23 | Confirmada; início e avanço de tempo |
| 8 | 16 | Colin Jarvis &#124; Head of Forward Deployed Engineering at OpenAI: Trust. Product. Impact. | Altimeter Capital | https://www.youtube.com/watch?v=cBD7_R-Cizg | Inglês | 00:40:05 | Confirmada; início e avanço de tempo |

Carga horária dos 16 vídeos, com durações confirmadas: **9h 33min 46s**. Não inclui práticas nem representa horas assistidas.

## Adequação, custos e pendências

- @odeusdaia divulga curso e templates para membros, mas os capítulos 01:33–14:50 apresentam comparação independente. A atividade exige desenho próprio, sem template. Os capítulos descrevem a comparação e sua aplicação sem aquisição do template; não foi feita revisão integral do vídeo.
- Hashtag divulga curso e download de arquivos. A atividade usa política sintética escrita pelo aluno, sem cadastro ou download. A demonstração usa API paga; alternativa simulada descrita acima.
- MATH e Grafana demonstram produtos próprios. Conceitos podem ser exercitados com autorização simulada e registros locais. A seleção se baseou nas descrições e nos capítulos didáticos, não em revisão integral; não são recomendações comerciais.
- LangChain HITL demonstra ferramentas com ações; o exercício restringe a revisão à sugestão, sem enviar e-mails ou mensagens.
- Inglês tem legendas automáticas en em todas as oito aulas; pt está listado nas aulas 1 e 2, pt-BR na aula 12. As demais não têm legenda portuguesa diretamente listada; tradução automática não foi testada. Dublagem automática não equivale a áudio original em português.
- Nos vídeos portugueses sem identificação explícita da variante de áudio, não foi inventado o código pt-BR.
- Nenhuma substituição definitiva: candidatos encontrados por competência e canal, pois não havia IDs fornecidos. A escolha precisa ser confrontada com eventuais links enviados depois.

## Histórico e sequência

O fluxo administrativo existente só edita learn paths. A validação inicial usou cópia estática em drafts/fde-v1/site/, fora de public/. Após autorização explícita, o curso foi integrado ao catálogo público, sem alterar funções administrativas ou o armazenamento de progresso. O curso entra após LangSmith em devs; Agentes permanece na trilha atual, como revisão opcional. Nenhuma ordem relativa anterior mudou. O diretório de rascunho permanece como evidência histórica; a publicação usa public/data/catalog.json.

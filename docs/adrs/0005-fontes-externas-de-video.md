# ADR 0005 — Fontes externas de vídeo

O catálogo aceita uma fonte por aula. Use o campo existente `youtubeUrl` para YouTube. Use `videoUrl` para URLs públicas no formato `https://vimeo.com/123` ou `https://x.com/perfil/status/123`. O validador restringe os domínios e formatos. O player deriva o iframe do Vimeo pelo ID e mantém o link externo. Para o X, o piloto abre o post na origem. A confirmação do cartão oficial via oEmbed não comprova reprodução de vídeo incorporado.

A curadoria registra autoria, duração, acesso gratuito e, no Vimeo, confirma que o player funciona no domínio do IAFLIX. O conteúdo continua hospedado no provedor. IDs de aulas existentes preservam o progresso.

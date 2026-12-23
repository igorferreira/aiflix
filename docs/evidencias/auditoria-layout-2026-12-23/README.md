# Auditoria de layout e contraste — 23/12/2026

A auditoria local no Chromium do preview cobriu 105 rotas. A amostra completa inclui a home, 11 páginas internas de curso, 11 páginas compartilháveis e 82 páginas de aula.

| Largura CSS | Fonte original | Fonte a 200% |
|---|---:|---:|
| 390 px | 105/105 | 105/105 |
| 768 px | 105/105 | 105/105 |
| 1440 px | 105/105 | 105/105 |
| Total | 315/315 | 315/315 |

Cada combinação de rota, largura e tamanho de fonte tem um resultado agregado. A verificação inspecionou carregamento da rota, largura do documento, imagens com falha de carregamento, recorte de texto e presença de contorno ao focar os controles visíveis avaliados. As 630 combinações passaram após a correção. A página compartilhável de Harness antes excedia a largura em 21 px com fonte a 200% e viewport de 390 px. A correção permite quebrar palavras longas.

## Contraste

O procedimento usou a cor computada do texto e o fundo opaco mais próximo na árvore do documento. Converteu os canais sRGB para valores lineares, calculou a luminância relativa com pesos 0,2126, 0,7152 e 0,0722 e aplicou a razão (L mais claro + 0,05) / (L mais escuro + 0,05). O limiar foi 4,5:1 para texto normal e 3:1 para texto grande, definido como 24 px ou 18,67 px com peso a partir de 700.

Os menores valores medidos no tamanho original foram **5,66:1** para texto normal e **15,83:1** para texto grande. O botão primário em hover alcançou **4,61:1**, calculado diretamente das cores CSS do estado.

## Capturas

Página compartilhável de Harness, com fonte original, em três larguras CSS. As capturas foram revisadas e contêm apenas conteúdo público do catálogo.

- [390 px](harness-390.png)
- [768 px](harness-768.png)
- [1440 px](harness-1440.png)

## Limites

O teste de 200% duplicou os tamanhos computados de fonte por elemento, com a largura CSS fixa. Zoom nativo, motores de navegador adicionais e dispositivos físicos ficaram fora deste ensaio. A medição de contraste cobre texto HTML visível sobre fundos CSS sólidos e não amostra pixels de imagens ou degradês. A checagem de foco inspecionou o contorno computado após foco programático e não certifica a ordem completa de navegação com Tab. Os controles internos e textos do iframe externo do YouTube estão fora da auditoria. Os resumos compactos da home preservam links para consultar o conteúdo integral.

## Publicação e confirmação remota

Commit de produto `30007597fab5e734db311a2b1e8527ac8e3c0667`, deployment `dpl_8nDiczmXscRWqZQnWUEkfamw2pGC`, READY. Alias https://iaflix.vercel.app atribuído ao deployment.

O CSS público confere byte a byte com o arquivo validado: SHA-256 `873a9f4b956edeaae49cf63a556306c219c97d22632cd3441be39d565c0c6afe`. As 11 páginas compartilháveis e suas 11 imagens sociais responderam HTTP 200.

No navegador de produção, Harness foi revalidado em 390/768/1440 px: capas com `object-fit: contain`, dimensões 351×184, 691×363 e 860×452; ausência de overflow horizontal com fontes originais e duplicadas. A primeira navegação imediatamente após a troca do alias ainda apresentou o CSS anterior; nova navegação confirmou a versão publicada.

A matriz completa de 630 combinações foi executada localmente; em produção repetimos o caso corrigido nas três larguras e confirmamos a identidade do CSS. Não houve ensaio em dispositivos físicos.

---
title: "AdSense em Flutter Web: pacote oficial só para jogos e CSP estrito com nonce"
type: trap
created: 2026-11-21
moc: "Tecnologias Web"
tags: [trap, outlet_promo]
candidate_id: "74e4d26d"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# AdSense em Flutter Web: pacote oficial só para jogos e CSP estrito com nonce

## Contexto
O candidato descreve um problema relacionado à integração de AdSense em aplicativos Flutter Web. O pacote `google_adsense` (labs.flutter.dev) é mencionado como uma opção, mas ele tem limitações significativas, especialmente para sites que não são classificados como jogos.

## Detalhes
- **Limitações do pacote `google_adsense`:**
  - Suporta apenas jogos aprovados no H5 Games Ads.
  - Requer um Content Security Policy (CSP) estrito com nonce por resposta e unsafe-eval, o que dificulta a implementação em aplicativos Flutter Web.

- **Implicações práticas:**
  - O CSP estrito com nonce obriga a uso de um `index.html` dinâmico.
  - Aplicativos em canvas que requerem autenticação tendem a falhar na revisão do site.

## Próximos passos
- **Considerar alternativas:**
  - Em vez de usar o pacote `google_adsense`, o candidato sugere começar pelo AdMob no nativo, que pode oferecer mais flexibilidade e suporte para aplicativos Flutter Web.

- **Investigar soluções alternativas:**
  - Explorar outras bibliotecas ou serviços de publicidade que possam ser compatíveis com os requisitos do projeto `outlet_promo`.

## Conexões
- [[Tecnologias Web]]

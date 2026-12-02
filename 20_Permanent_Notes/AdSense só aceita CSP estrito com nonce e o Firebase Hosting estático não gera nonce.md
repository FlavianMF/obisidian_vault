---
title: "AdSense só aceita CSP estrito com nonce, e o Firebase Hosting estático não gera nonce"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "00e68200"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# AdSense só aceita CSP estrito com nonce, e o Firebase Hosting estático não gera nonce

## Contexto
O AdSense documenta suporte só a Content Security Policy (CSP) estrito, que inclui nonce por resposta, 'strict-dynamic', e 'unsafe-eval'. A lista de domínios não é suportada. O Firebase Hosting serve cabeçalhos fixos, o que impede a geração dinâmica de nonce.

## Detalhes
- **Fonte**: [support.google.com/adsense/answer/16283098](https://support.google.com/adsense/answer/16283098)
- **Visto em**: outlet_promo (Flutter Web PWA), 2026-10-23

## Armadilhas
- Firebase Hosting não gera nonce dinamicamente, o que bloqueia a implementação de CSP estrito necessária para AdSense.
- O index.html precisa ser gerado por uma função (Cloud Run/Functions) para incluir nonce.
- connect-src/img-src/frame-src fechados bloqueiam o anúncio.

## Próximos passos
- Investigar como implementar CSP estrito em Firebase Hosting usando Cloud Functions.
- Avaliar a viabilidade de usar 'strict-dynamic' e 'unsafe-eval' como alternativa.
- Testar a implementação em um ambiente de desenvolvimento para garantir que o anúncio funcione corretamente.

## Conexões
- [[Design de Interface com Agente]]

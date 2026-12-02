---
title: "ChatGPT Apps SDK virou Plugins e proíbe anúncio e assinatura"
type: trap
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, trap, outlet_promo]
source_inbox: "3ef6fb73-chatgpt-apps-sdk-virou-plugins-e-proibe-anuncio-e-assinatura.md"
tier: "L2"
score: 0.84
provenance: sb-nightly-triage
confidence: low
---

# ChatGPT Apps SDK virou Plugins e proíbe anúncio e assinatura

Em 2026 o Apps SDK da OpenAI virou 'Plugins' (developers.openai.com/plugins). UI segue o padrão MCP Apps (também roda no Claude). Diretrizes: proibido anúncio, bem digital e assinatura (só bem físico com checkout externo), metadados não podem anunciar promoções/descontos nem usar marca de terceiros, sem pedir localização precisa. Submissão exige identidade verificada e domínio próprio com /.well-known/openai-apps-challenge, então URL *.supabase.co não serve.

---
title: ChatGPT Apps SDK virou Plugins e proíbe anúncio e assinatura
type: trap
tags: [chatgpt, openai, plugins, advertising, subscription]
created: 2026-11-09
summary: Em 2026 o Apps SDK da OpenAI virou 'Plugins' (developers.openai.com/plugins). UI segue o padrão MCP Apps (também roda no Claude). Diretrizes: proibido anúncio, bem digital e assinatura (só bem físico com checkout externo), metadados não podem anunciar promoções/descontos nem usar marca de terceiros, sem pedir localização precisa. Submissão exige identidade verificada e domínio próprio com /.well-known/openai-apps-challenge, então URL *.supabase.co não serve.
confidence: low

## Contexto
A OpenAI anunciou uma mudança significativa em seu Apps SDK, transformando-o em 'Plugins'. Esta alteração implica em novas diretrizes e restrições para o desenvolvimento de aplicativos.

## Detalhes
- **Data da mudança**: 2026
- **URL do novo SDK**: [developers.openai.com/plugins](https://developers.openai.com/plugins)
- **UI padrão**: MCP Apps (roda também no Claude)
- **Diretrizes**:
  - Proibido anúncio
  - Bem digital e assinatura (só bem físico com checkout externo)
  - Metadados não podem anunciar promoções/descontos nem usar marca de terceiros
  - Sem pedir localização precisa
- **Requisitos de submissão**:
  - Identidade verificada
  - Domínio próprio com /.well-known/openai-apps-challenge
  - URL *.supabase.co não serve

## Próximos passos
- Revisar as novas diretrizes e ajustar o projeto `outlet_promo` conforme necessário.
- Verificar a possibilidade de usar um domínio próprio que atenda aos requisitos.
- Atualizar a documentação do projeto para refletir as mudanças.

## Conexões
- [[Design de Interface com Agente]]

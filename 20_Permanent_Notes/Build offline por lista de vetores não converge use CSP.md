---
title: "Build offline por lista de vetores não converge; use CSP"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [deck-engine, build, CSP, offline, vectors]
source_inbox: "9b58be26-build-offline-por-lista-de-vetores-nao-converge-use-csp.md"
tier: "L3"
score: 0.887
provenance: sb-nightly-triage
confidence: low
---

# Build offline por lista de vetores não converge; use CSP

No autobuild do deck-engine (sprint 4), o build do HTML único recusava URL externa vetor por vetor. Em 3 rodadas o Evaluator achou classe nova a cada vez (srcdoc, entidade HTML, escape CSS, svg title, image-set(var()), data: em iframe). Garantia de zero rede deve vir de contenção: meta CSP default-src 'none' com data:/blob:/inline; a lista vira camada extra.

# Build offline por lista de vetores não converge; use CSP

## Contexto
No autobuild do deck-engine (sprint 4), o build do HTML único recusava URL externa vetor por vetor. Em 3 rodadas o Evaluator achou classe nova a cada vez (srcdoc, entidade HTML, escape CSS, svg title, image-set(var()), data: em iframe). Garantia de zero rede deve vir de contenção: meta CSP default-src 'none' com data:/blob:/inline; a lista vira camada extra.

## Detalhes
- **Project**: deck-engine
- **Source**: agent
- **Count**: 1
- **Sessions**: 1
- **Session IDs**: b44bc788-633b-47f6-8bc6-04a972be355c

## Próximos passos
- Implementar meta CSP com `default-src 'none'` e permitir `data:/blob:/inline`.
- Testar a implementação em diferentes cenários para garantir que o build funcione offline.
- Documentar a solução e atualizar os procedimentos de build.

## Conexões
- [[Design de Interface com Agente]]

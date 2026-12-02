---
title: "Converter spec pai em story quebra links ../index.md dos tickets"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "f4a13ade"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Converter spec pai em story quebra links ../index.md dos tickets

## Contexto
Os tickets que linkam `../index.md` para seções do plano passam a abrir a story sem a seção. Este problema ocorre quando o plano é movido para `plano/index.md`.

## Detalhes
- **Projeto**: dotfiles
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: ["89fd747b-16fe-4394-88c5-326897f804a2"]

## Próximos passos
- Planeje a troca dos links para `../plano/index.md` nos filhos do plano.

## Conexões
- [[Design de Interface com Agente]]

---
title: "hooks.json do agy guarda caminho absoluto do checkout que renderizou"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-clever-badger-8f039df7bb39]
candidate_id: "a32e013e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# hooks.json do agy guarda caminho absoluto do checkout que renderizou

## Contexto
O arquivo `hooks.json` do agy guarda caminhos absolutos dos checkouts que renderizaram. Isso pode levar a problemas quando o worktree é removido, pois os caminhos guardados se tornam inválidos.

## Detalhes
- **render_config.sh**: Este script substitui `@REPO@` pela raiz do repositório.
- **Worktree**: Quando um checkout é feito em um worktree, o agy grava caminhos absolutos que podem não ser válidos quando o worktree é removido.
- **make antigravity-config**: Para evitar problemas com caminhos inválidos, é recomendado rodar `make antigravity-config` no checkout principal.

## Próximos passos
- Verificar se há outros scripts que podem estar afetados por caminhos absolutos.
- Considerar a implementação de um sistema de resolução de caminhos mais robusto.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

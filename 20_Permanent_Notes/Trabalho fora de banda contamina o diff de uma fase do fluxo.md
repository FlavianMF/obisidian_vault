---
title: "Trabalho fora de banda contamina o diff de uma fase do fluxo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "c87ea9ba"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Trabalho fora de banda contamina o diff de uma fase do fluxo

## Contexto
No ecc-dev, uma feature pedida fora do plano (release-quota) foi feita na mesma árvore de trabalho do run. O relatório do implement não a citou e chamou index.html de 'já modificado', que trazia um slug fixo de depuração.

## Detalhes
Antes da fase commit, compare o diff com o relatório e separe os hunks com git add -p, ou rode o trabalho fora de banda em worktree própria.

## Próximos passos
- Verificar o diff entre o relatório e a árvore de trabalho.
- Separar os hunks relevantes usando `git add -p`.
- Considerar o uso de worktree para evitar contaminação do diff.

## Conexões
- [[Design de Interface com Agente]]

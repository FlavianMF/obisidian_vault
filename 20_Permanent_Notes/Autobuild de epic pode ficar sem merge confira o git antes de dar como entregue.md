---
title: "Autobuild de epic pode ficar sem merge: confira o git antes de dar como entregue"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, relatorio]
candidate_id: "028e57bb"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Autobuild de epic pode ficar sem merge: confira o git antes de dar como entregue

## Contexto
O problema ocorre quando o artefato do Traycer indica conclusão, mas os sprints 6-9 do pc-ctl e llm-batch estão localizados apenas na branch `traycer/dotfiles-control-pc`. Além disso, o hook `sb-prune` está registrado no master apesar de `sb.py prune` não existir.

## Detalhes
- **Artefato do Traycer**: Indica conclusão.
- **Branches afetadas**: `traycer/dotfiles-control-pc`, `pc-ctl`, `llm-batch`.
- **Hook**: `sb-prune` registrado no master, mas `sb.py prune` não existe.

## Próximos passos
1. Verifique com `git branch --contains <commit-hash>` para identificar quais branches contêm o commit em questão.
2. Use `git merge-tree --write-tree --name-only <commit-hash> <other-commit-hash>` para comparar as diferenças entre as branches.
3. Confirme a integridade dos artefatos e das branches antes de classificar como entregue.

## Conexões
- [[Design de Interface com Agente]]

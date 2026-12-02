---
title: "Motor de flows espera PRD no worktree do run"
type: trap
created: 2026-11-21
moc: "Metodologia de Projetos"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "657cbccc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Motor de flows espera PRD no worktree do run

## Contexto
O motor de flows espera que o PRD (Product Requirements Document) esteja presente no worktree do run, conforme a fase manual prd do ecc-dev.

## Detalhes
Se o PRD foi gravado no checkout principal, o motor fica awaiting output. Para resolver isso, é necessário:
1. Copiar o arquivo PRD para o worktree do run.
2. Ou, gravar o PRD diretamente no worktree do run.

## Próximos passos
- Verificar se o PRD está no checkout principal.
- Se estiver, copiar o arquivo para o worktree do run.
- Se não estiver, gravar o PRD diretamente no worktree do run.

## Conexões
- [[Metodologia de Projetos]]

---
title: "supabase db push e migrations de branches paralelas"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "e1447b00"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# supabase db push e migrations de branches paralelas

## Contexto
O problema ocorre quando se tenta realizar um `db push` em uma branch que contém migrations locais anteriores à última aplicada no remoto. Sem a flag `--include-all`, o Supabase pode renumerar as migrations da branch que entra por último, causando conflitos no deploy.

## Detalhes
- **Problema**: A branch com timestamp mais antigo falha no deploy.
- **Comportamento**: A fase que entra por último renumera as próprias migrations antes do merge.
- **Solução sugerida**: Usar a flag `--include-all` para incluir todas as migrations locais.

## Próximos passos
- Confirmar o comportamento no primeiro caso real.
- Documentar o problema e a solução.
- Implementar a flag `--include-all` em todos os pipelines de deploy.

## Conexões
- [[Design de Interface com Agente]]

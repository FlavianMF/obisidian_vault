---
title: "Hook que engole erro esconde subcomando inexistente"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-obisidian-google-keep]
candidate_id: "4d27bc4d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Hook que engole erro esconde subcomando inexistente

## Contexto
O script `sb-prune.sh` chama o hook `prune` de `sb.py`, mas este hook não existe. O erro é mascarado por `2>/dev/null` e `exit 0`, o que oculta o problema.

## Detalhes
- **Script**: `sb-prune.sh`
- **Chamada**: `sb.py prune hook`
- **Problema**: Hook inexistente
- **Mascaramento**: Erro mascarado por `2>/dev/null` e `exit 0`
- **Efeito**: O erro não é visível, e o script continua a funcionar sem o hook.

## Próximos passos
1. Teste manualmente o hook `prune` de `sb.py` com stdin vazio.
2. Verifique o exit code para confirmar se o erro foi corretamente mascarado.
3. Corrija ou remova a chamada ao hook inexistente.

## Conexões
- [[Design de Interface com Agente]]

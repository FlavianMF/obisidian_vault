---
title: "Hook com 2>/dev/null e exit 0 esconde subcomando inexistente"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-obisidian-google-keep]
candidate_id: "9bab28eb"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Hook com 2>/dev/null e exit 0 esconde subcomando inexistente

## Contexto
O script `sb-prune.sh` chamava o comando `sb.py prune hook`, que não existia no branch `master`. O hook foi configurado para descartar quaisquer erros (`2>/dev/null`) e sair com código de status 0, o que fez com que o erro fosse silenciado.

## Detalhes
- **Script**: `sb-prune.sh`
- **Comando invocado**: `sb.py prune hook`
- **Problema**: O comando não existe no branch `master`, mas o hook descarta o erro e sai com 0, fazendo com que o erro fique oculto.
- **Consequência**: O hook foi registrado e morto sem que ninguém notasse o erro.

## Próximos passos
- Rode o comando do hook à mão (`sb.py prune hook`) para verificar se ele realmente existe e funciona corretamente.
- Atualize o script `sb-prune.sh` para verificar a existência do comando antes de invocá-lo.

## Conexões
- [[Design de Interface com Agente]]

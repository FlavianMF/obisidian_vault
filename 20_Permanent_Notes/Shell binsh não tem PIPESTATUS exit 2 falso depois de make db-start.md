---
title: "Shell /bin/sh não tem PIPESTATUS: exit 2 falso depois de make db-start"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "a217666d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Shell /bin/sh não tem PIPESTATUS: exit 2 falso depois de make db-start

## Contexto
Num shell Traycer (posix /bin/sh), o comando `cmd | rg ...; echo exit ${PIPESTATUS[0]}` falha com 'Bad substitution' e sai 2, mesmo que o comando `cmd` tenha sido bem-sucedido.

## Detalhes
O problema ocorre porque `/bin/sh` não suporta a variável `PIPESTATUS`. Para obter o código de saída do último comando executado em uma pipeline, é necessário usar `bash -c` ou outra shell que suporte `PIPESTATUS`.

## Próximos passos
- Rode o comando com `bash -c 'cmd | rg ...; echo exit ${PIPESTATUS[0]}'`.
- Ou leia o código de saída sem `PIPESTATUS`, por exemplo, usando `echo $?`.

## Conexões
- [[Design de Interface com Agente]]

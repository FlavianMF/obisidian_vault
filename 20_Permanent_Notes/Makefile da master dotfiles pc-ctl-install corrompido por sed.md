---
title: "Makefile da master dotfiles: pc-ctl-install corrompido por sed"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "3bef772d"
tier: "L1"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Makefile da master dotfiles: pc-ctl-install corrompido por sed

## Contexto
O problema ocorreu no Makefile da master dotfiles, especificamente no arquivo `pc-ctl-install`. Durante um rename em massa, foi gerado o caminho `bin/sb bin/pc-ctl`, o que causou problemas ao utilizar `ln -sfn` e nas linhas de help do `pc-ctl-install`.

## Detalhes
- **Arquivo afetado**: `pc-ctl-install`
- **Problema**: O rename em massa gerou `bin/sb bin/pc-ctl` no destino de `ln -sfn`.
- **Impacto**: As linhas de help do `pc-ctl-install` foram corrompidas.
- **Lista de lint**: 'bin/sb bin/pc-ctl' são dois arquivos legítimos.

## Próximos passos
- Confirme os arquivos `bin/sb` e `bin/pc-ctl` antes de realizar qualquer alteração.
- Verifique as linhas de help do `pc-ctl-install` para garantir que não tenham sido corrompidas.
- Considere refatorar o rename em massa para evitar conflitos futuros.

## Conexões
- [[Design de Interface com Agente]]

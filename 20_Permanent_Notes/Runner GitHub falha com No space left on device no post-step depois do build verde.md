---
title: "Runner GitHub falha com No space left on device no post-step depois do build verde"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [github, ci, android, disk-space]
source_inbox: "fff53e3b-runner-github-falha-com-no-space-left-on-device-no-post-step.md"
tier: "L3"
score: 0.92
provenance: sb-nightly-triage
confidence: low
---

# Runner GitHub falha com No space left on device no post-step depois do build verde

Job android do CI fica vermelho sem step falho (todos success, post-step quebra) e o deploy a jusante vira skipped. Anotação do check-run mostra o IOException. Libere disco no início (dotnet, ghc, CodeQL, boost), mantenha o Android SDK, imprima df -h antes e depois.

# Runner GitHub falha com No space left on device no post-step depois do build verde

## Contexto
O job android do CI está falhando com o erro "No space left on device" durante o post-step, apesar de todos os outros steps terem sucesso. O deploy a jusante é marcado como skipped.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent
- **Anotação do check-run**: IOException

## Próximos passos
1. Libere espaço no disco inicializando o processo com as seguintes bibliotecas: dotnet, ghc, CodeQL e boost.
2. Mantenha o Android SDK instalado.
3. Adicione comandos `df -h` antes e depois do post-step para monitorar o uso de disco.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Sync de artifact Traycer apaga file:// em código inline"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, handoff-autobuild-engine]
candidate_id: "ae9465d9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Sync de artifact Traycer apaga file:// em código inline

## Contexto
O problema ocorre no projeto `handoff-autobuild-engine`, onde o sync do host em artifact Traycer está alterando o texto inline `file://` para `@//` ou removendo-o completamente. Isso afeta a integridade dos links locais em documentos markdown.

## Detalhes
- **Artefato**: artifact Traycer
- **Projeto**: handoff-autobuild-engine
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: b44bc788-633b-47f6-8bc6-04a972be355c

## Armadilhas
- O sync do host pode remover ou alterar corretamente o texto `file://`, resultando em links inválidos.
- A ausência de feedback sobre a modificação pode levar a confusão e erros futuros.

## Próximos passos
- Verificar se a versão atualizada do artifact Traycer resolve o problema.
- Implementar um workaround temporário para garantir que os links locais continuem funcionando.
- Documentar o problema e a solução em um documento de conhecimento interno.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

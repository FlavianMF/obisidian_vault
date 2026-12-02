---
title: "Wrapper em PATH para provider do Traycer em vez de patch no runtime"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-clever-badger-8f039df7bb39]
candidate_id: "2fa189bd"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Wrapper em PATH para provider do Traycer em vez de patch no runtime

## Contexto
O provider Traycer pode ser configurado para resolver o binário no PATH usando `selected.kind=path` em `~/.traycer/host/config/provider-overrides.json`. Este método requer o uso de um companion chamado `localharness_external`.

## Detalhes
- **Provider Traycer**: Configuração do provider Traycer para usar `selected.kind=path`.
- **Path**: O binário Traycer é resolvido no PATH.
- **Companion**: O companion `localharness_external` deve estar presente ao lado do binário Traycer.
- **Pack Gerenciado**: O pack gerenciado tem um digest assinado, portanto, não deve ser editado diretamente.
- **agy_acp_server**: Ao rodar o agy_acp_server, é necessário passar o parâmetro `--uid=` para evitar o erro "Group nobody not found".

## Próximos Passos
1. Verificar a existência do companion `localharness_external`.
2. Configurar o provider Traycer com `selected.kind=path` em `~/.traycer/host/config/provider-overrides.json`.
3. Rodar o agy_acp_server com o parâmetro `--uid=` para evitar erros de grupo.

## Conexões
- [[Design de Interface com Agente]]

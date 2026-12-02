---
title: "CSP de prod no emulador do Firebase barra o Supabase local"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "ed8bee42"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# CSP de prod no emulador do Firebase barra o Supabase local

## Contexto
Ao executar `firebase emulators:start`, os headers definidos no arquivo `firebase.json` são aplicados, incluindo um `connect-src` que barraria a conexão com `http://127.0.0.1:54321`, o endereço do Supabase local.

## Detalhes
- **Problema**: O CSP de produção barra a conexão com o Supabase local.
- **Solução**: Criar um arquivo `firebase.local.json` que contém apenas a origem de loopback (`http://127.0.0.1`) no campo `CONFIG`, e usar a opção `--config` ao iniciar os emuladores.

## Próximos passos
1. Criar o arquivo `firebase.local.json` com o conteúdo apropriado.
2. Ignorar o arquivo `firebase.local.json` no `.gitignore`.
3. Executar os emuladores usando o comando `firebase emulators:start --config firebase.local.json`.

## Conexões
- [[Design de Interface com Agente]]

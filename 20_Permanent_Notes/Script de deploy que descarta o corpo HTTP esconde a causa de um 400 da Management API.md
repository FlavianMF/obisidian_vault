---
title: "Script de deploy que descarta o corpo HTTP esconde a causa de um 400 da Management API"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "8274ff51"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Script de deploy que descarta o corpo HTTP esconde a causa de um 400 da Management API

apply_auth_config.sh imprime 'HTTP 400 (o token precisa de auth_config_write)' para qualquer não-2xx e não mostra o corpo, entao 400 (validacao) parece problema de escopo (401/403). Diagnostico local: rodar o script com CURL apontando para um wrapper que imprime o -o file em /dev/tty.

## Conexões
- [[Design de Interface com Agente]]

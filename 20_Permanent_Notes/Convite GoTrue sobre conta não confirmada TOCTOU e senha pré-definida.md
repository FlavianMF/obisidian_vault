---
title: "Convite GoTrue sobre conta não confirmada: TOCTOU e senha pré-definida"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [gotrue, security, sql, service_role]
source_inbox: "cd76ff01-convite-gotrue-sobre-conta-nao-confirmada-toctou-e-senha-pre.md"
tier: "L3"
score: 0.73
provenance: sb-nightly-triage
confidence: low
---

# Convite GoTrue sobre conta não confirmada: TOCTOU e senha pré-definida

inviteUserByEmail reaproveita a linha de uma conta não confirmada, e a senha escolhida por quem se cadastrou antes pode sobreviver. Apagar com deleteUser(id) após ler 'não confirmada' pode atingir conta confirmada no meio.

## Conexões
- [[Design de Interface com Agente]]

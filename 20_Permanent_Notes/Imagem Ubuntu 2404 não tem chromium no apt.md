---
title: "Imagem Ubuntu 24.04 não tem chromium no apt"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "7cab18ce"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Imagem Ubuntu 24.04 não tem chromium no apt

No ubuntu:24.04 'apt install chromium' não tem candidato e chromium-browser é stub de snap. Em container use Chrome for Testing com versão e sha256 fixos (storage.googleapis.com/chrome-for-testing-public) mais as libs via apt.

## Conexões
- [[Design de Interface com Agente]]

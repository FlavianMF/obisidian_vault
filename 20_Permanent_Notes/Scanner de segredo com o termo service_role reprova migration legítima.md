---
title: "Scanner de segredo com o termo service_role reprova migration legítima"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, prd2-2-auth]
candidate_id: "8bd1f5e0"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Scanner de segredo com o termo service_role reprova migration legítima

No outlet_promo, toda migration faz grant ... to service_role. Um inegociável de segredo que procura o termo puro reprova código correto. Procure a chave (SERVICE_ROLE_KEY, service_role_key com valor) e o JWT (eyJ...).

## Conexões
- [[Design de Interface com Agente]]

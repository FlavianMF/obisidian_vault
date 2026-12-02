---
title: "Baseline do Claude Code com Traycer passa de 85k tokens"
type: concept
created: 2026-11-13
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [traycer, claude, tokens, webnar, iot, genai, snappy, octopus]
source_inbox: "9e12c204-baseline-do-claude-code-com-traycer-passa-de-85k-tokens.md"
tier: "L3"
score: 0.787
provenance: sb-nightly-triage
confidence: low
---

# Baseline do Claude Code com Traycer passa de 85k tokens

Tools ocupam 62% do baseline (Artifact 36,9k chars, 38 traycer_a2a). Regras tipo 'pare em 80k tokens' disparam antes do 1o turno. Use tokens adicionados depois do baseline. Nao baixe paginas inteiras de doc via WebFetch: custam milhares de tokens.

# Baseline do Claude Code com Traycer passa de 85k tokens

## Contexto
O projeto **traycer-webnar-iot-genai-snappy-octopus** enfrenta um problema onde o baseline do Claude Code com Traycer ultrapassa os 85k tokens. Isso resulta em uma alta utilização dos tools, ocupando 62% do baseline (Artifact 36,9k chars, 38 traycer_a2a).

## Detalhes
- **Tools**: O uso de tools está significativamente alto, ocupando 62% do baseline.
- **Regras**: Regras tipo 'pare em 80k tokens' disparam antes do 1o turno, o que pode levar a interrupções inesperadas.
- **Solução**: É recomendado usar tokens adicionados depois do baseline para evitar interrupções.
- **Prevenção**: Evite baixar páginas inteiras de documentos via WebFetch, pois isso custa milhares de tokens.

## Próximos passos
1. Implementar a utilização de tokens adicionados após o baseline.
2. Revisar e ajustar regras para evitar interrupções prematuras.
3. Monitorar a utilização de tokens para garantir que não ultrapasse os limites.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

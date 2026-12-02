---
title: "Query params de cache-busting em assets quebram testes de contrato de template"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-obisidian-vault-visual]
candidate_id: "8f375d2a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Query params de cache-busting em assets quebram testes de contrato de template

## Contexto
Adicionar query params como `?v=hash` a assets estáticos para forçar um reload em QA quebra testes unitários que validam a lista exata de URLs de scripts locais.

## Detalhes
- **Problema**: Adicionar query params de cache-busting (`?v=hash`) a assets estáticos quebrou testes unitários que validavam a lista exata de URLs de scripts locais.
- **Impacto**: Testes de contrato de template falharam, o que afetou a confiabilidade do build em QA.
- **Solução Alternativa**: Prefira reiniciar o servidor e forçar um reload sem cache no client para evitar problemas com os testes.

## Próximos passos
1. Revisar os testes unitários para entender como eles validam a lista exata de URLs de scripts locais.
2. Implementar uma estratégia para reiniciar o servidor automaticamente em ambientes de QA, se necessário.
3. Documentar o processo de reload sem cache no client para evitar problemas futuros.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

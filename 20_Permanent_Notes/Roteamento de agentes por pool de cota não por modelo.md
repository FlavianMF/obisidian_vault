---
title: "Roteamento de agentes por pool de cota, não por modelo"
type: decision
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [decision, traycer-clever-badger-8f039df7bb39]
candidate_id: "a7a4e119"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Roteamento de agentes por pool de cota, não por modelo

## Contexto
Em orquestração multi-harness (Traycer), é necessário decidir qual modelo usar com base no pool de cota disponível. A decisão deve priorizar a utilização de assinaturas de maior valor antes de recorrer a opções mais econômicas.

## Detalhes
- **Prioridade 1**: Assinatura Claude Pro
- **Prioridade 2**: Google AI Pro (com Claude Opus/Sonnet em bucket separado)
- **Prioridade 3**: Dólar

Sonnet é responsável por orquestrar e Opus entra apenas por gatilho. Trabalho acoplado fica inline, com sessões até 100k e handoff em 80k. Antes do fan-out, é necessário realizar uma guarda de cota para evitar sobrecargas.

## Próximos passos
- Implementar a lógica de roteamento no código Traycer.
- Testar a implementação em diferentes cenários de cota e modelos.
- Monitorar o desempenho e ajustar a prioridade dos modelos conforme necessário.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

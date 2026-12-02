---
title: "Detector de telefone dá falso positivo em UUID"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [pii, analytics, uuid, regex]
source_inbox: "769a03f2-detector-de-telefone-da-falso-positivo-em-uuid.md"
tier: "L3"
score: 0.917
provenance: sb-nightly-triage
confidence: low
---

# Detector de telefone dá falso positivo em UUID

UUID tem trecho de 12 dígitos (ex.: ...-426614174000); regex de telefone para bloquear PII em eventos de analytics marca IDs como telefone. Libere valor que casa UUID completo antes de aplicar o regex de telefone.

# Detector de telefone dá falso positivo em UUID

## Contexto
No projeto `outlet_promo`, um detector de telefone foi implementado para bloquear PII (Informações Pessoais Identificáveis) em eventos de analytics. No entanto, o detector está dando falso positivo em IDs UUID que contêm um trecho de 12 dígitos.

## Detalhes
- **UUID**: UUIDs têm um formato específico, incluindo um trecho de 12 dígitos (ex.: ...-426614174000).
- **Regex de telefone**: O regex atual está sendo usado para identificar IDs que podem ser telefones, o que resulta em falso positivo com UUIDs.
- **Impacto**: IDs UUID que são detectados como telefones podem ser bloqueados incorretamente, levando a perda de dados valiosos.

## Próximos passos
1. **Revisar regex**: Revisar o regex atual para garantir que ele não detecte UUIDs como telefones.
2. **Testes adicionais**: Realizar testes adicionais com UUIDs e IDs reais de telefone para validar a correção do detector.
3. **Documentação**: Atualizar a documentação do projeto `outlet_promo` para refletir as mudanças realizadas.

## Conexões
- [[Design de Interface com Agente]]

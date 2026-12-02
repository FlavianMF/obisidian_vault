---
title: "Restrição de piloto copiada como regra do projeto"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-obisidian-vault-visual]
candidate_id: "18c479ac"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Restrição de piloto copiada como regra do projeto

## Contexto
Ao generalizar um prompt de piloto, é importante separar a restrição do piloto da regra do repo e da regra global. O fluxo nativo do outlet_promo usa /ecc:prp-* e abre PR. No entanto, foi notado que a restrição do piloto foi copiada como regra do projeto, o que pode levar a problemas de consistência.

## Detalhes
- **Prompt de piloto**: Não invocar ecc:*, agentes não abrem PR.
- **Fluxo nativo**: Usa /ecc:prp-* e abre PR.
- **Arquivo de regra**: traycer-ecc.md
- **Branch**: develop

## Armadilhas
- A restrição do piloto foi copiada como regra do projeto, o que pode levar a inconsistências.
- O arquivo traycer-ecc.md não estava na branch develop.

## Próximos passos
- Verificar se a restrição do piloto deve ser mantida separada da regra do repo e da regra global.
- Confirmar a existência do arquivo traycer-ecc.md na branch develop.
- Atualizar a regra do projeto conforme necessário.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

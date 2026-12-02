---
title: "git describe com duas tags no mesmo commit é ambíguo em teste"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-agent-flows-pilot]
candidate_id: "1de342c0"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git describe com duas tags no mesmo commit é ambíguo em teste

## Contexto
Durante o processo de bump semver, foi identificado um comportamento inesperado do comando `git describe`. Quando duas tags (por exemplo, v1.0.0 e v1.4.2) são aplicadas ao mesmo commit, o comando `git describe` escolhe uma delas, resultando em um resultado enganoso.

## Detalhes
O problema ocorre porque `git describe` prioriza a tag mais recente. Isso pode levar a confusão, especialmente em ambientes de CI/CD onde as tags são usadas para controlar a versão do software.

Para evitar esse comportamento, é recomendado criar um novo commit para cada tag. Dessa forma, cada tag terá seu próprio contexto e `git describe` nãoará conflitos entre elas.

## Próximos passos
1. Reavaliar o processo de bump semver para garantir que cada tag esteja em um commit separado.
2. Atualizar os scripts de CI/CD para refletir essa prática.
3. Documentar o comportamento do `git describe` para evitar confusões futuras.

## Conexões
- [[Design de Interface com Agente]]

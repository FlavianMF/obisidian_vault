---
title: "Fake de CLI sob env -i precisa do estado por argv"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-agent-flows-t3-t4]
candidate_id: "4e26b655"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Fake de CLI sob env -i precisa do estado por argv

## Contexto
Quando se usa `env -i`, variáveis de ambiente não são passadas para o processo. Isso pode causar problemas em CLI falso que dependem dessas variáveis.

## Detalhes
- **Problema**: Variável de teste não chega ao processo do CLI falso.
- **Solução**: Passe o caminho do estado como argumento (--state).
- **Exemplo**: Em agents/flows, 'python3' resolve para o venv do harness2 sem pytest. Use `PYTHON=/usr/bin/python3 make flow-test`.

## Próximos passos
- Verificar se a solução funciona em todos os ambientes.
- Documentar o processo de passagem do estado como argumento.
- Testar em diferentes cenários para garantir a consistência.

## Conexões
- [[Design de Interface com Agente]]

---
title: "pytest do projeto flows-editor: python do PATH não tem pytest"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "5d4367c3"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pytest do projeto flows-editor: python do PATH não tem pytest

## Contexto
O problema ocorre quando o Python do venv `harness2` não está presente no PATH, resultando em falta de `pytest`.

## Detalhes
- **Projeto**: flv
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: 75543c7f-35bc-4aee-93fa-5d456116b314

## Armadilhas
- O Python do venv `harness2` não está no PATH, impedindo a execução de `pytest`.

## Próximos passos
- Verificar se o Python do venv `harness2` está corretamente instalado e configurado.
- Adicionar o Python do venv `harness2` ao PATH para que `pytest` possa ser executado diretamente.
- Considerar a utilização de comandos alternativos como `/usr/bin/python3 -m pytest` ou `make PYTHON=/usr/bin/python3. test_ecc_dev::test_every_node_uses_the_claude_profile`.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Harness2: canal claude_cli padrão é inalcançável"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, harness2]
candidate_id: "b10d9d58"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Harness2: canal claude_cli padrão é inalcançável

## Contexto
O problema ocorre em Harness2, onde o canal padrão do claude_cli não pode ser acessado. Isso é causado por uma incompatibilidade entre as configurações em `config.py` e `spec.py`.

## Detalhes
- **config.py**: Linha 176 usa `IMPROVER_MODEL` no `claude_cli`.
- **config.py**: Linha 184 exige que `IMPROVER_MODEL` contenha um '/'.
- **spec.py**: Linha 81 proíbe o uso de '/' em `claude_cli`.

As adapters usam `resolve_channel_model(None, None)`, que cai em opencode. Montar o `ChannelSpec` diretamente no adapter pode resolver o problema.

## Próximos passos
- Verificar se a modificação do `ChannelSpec` resolve o problema.
- Testar a implementação na Harness2.
- Documentar a solução e atualizar os testes relacionados.

## Conexões
- [[Design de Interface com Agente]]

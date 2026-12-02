---
title: "Limpeza do id antes da varredura apaga a forma de segredo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-vault]
candidate_id: "d685fc31"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Limpeza do id antes da varredura apaga a forma de segredo

## Contexto
O hook de Stop no projeto `autobuild-vault` limpa o `session_id` utilizando a expressão regular `[^A-Za-z0-9_-]`. Este processo pode afetar a forma como JWTs, Bearer tokens e URLs com senhas são processados pelo scanner.

## Detalhes
- **Problema**: Limpeza do `session_id` usando a expressão regular `[^A-Za-z0-9_-]` remove pontos, espaços e barras, o que pode alterar a forma dos JWTs, Bearer tokens e URLs com senhas.
- **Consequência**: Valores brutos não limpos podem passar pelo scanner, comprometendo a segurança.

## Próximos passos
- Varre o valor bruto antes de limpar.
- Implementa um teto de tamanho antes da varredura para evitar custos caros em sufixos.

## Conexões
- [[Design de Interface com Agente]]

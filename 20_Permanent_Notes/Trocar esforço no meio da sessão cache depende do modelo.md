---
title: "Trocar esforço no meio da sessão: cache depende do modelo"
type: concept
created: 2026-11-13
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [effortless-research, cache, model, experimental]
source_inbox: "6d132996-trocar-esforco-no-meio-da-sessao-cache-depende-do-modelo.md"
tier: "L2"
score: 0.817
provenance: sb-nightly-triage
confidence: low
---

# Trocar esforço no meio da sessão: cache depende do modelo

Opus 5.5, Sonnet 5.5, Haiku 5.5 e Fable 5.1 usam esforço por mensagem, preservando o cache. Opus 5 e modelos 4.x mandam só esforço de nível superior, regravando o cache inteiro.

# Trocar esforço no meio da sessão: cache depende do modelo

## Contexto
Claude Code 2.1.317 (firstParty): Opus 5.5, Sonnet 5.5, Haiku 5.5 e Fable 5.1 usam esforço por mensagem (beta per-turn-control-2026-07-01) e preservam o cache. Opus 5 e modelos 4.x mandam só esforço de nível superior, regravando o cache inteiro (teste: 0 lido, 51.579 gravado). Bedrock e CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS desligam o caminho por mensagem.

## Detalhes
- **Opus 5.5, Sonnet 5.5, Haiku 5.5 e Fable 5.1**: Usam esforço por mensagem, preservando o cache.
- **Opus 5 e modelos 4.x**: Mandam só esforço de nível superior, regravando o cache inteiro.
- **Bedrock e CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS**: Desligam o caminho por mensagem.

## Próximos passos
- Investigar como desativar a função de cache para modelos específicos.
- Testar a eficiência da sessão ao desativar a função de cache.
- Documentar os resultados e compartilhar com a equipe.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

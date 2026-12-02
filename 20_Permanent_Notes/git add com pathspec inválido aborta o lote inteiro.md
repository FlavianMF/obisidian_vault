---
title: "git add com pathspec inválido aborta o lote inteiro"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "f964e72e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git add com pathspec inválido aborta o lote inteiro

## Contexto
O comando `git add` é usado para adicionar arquivos ao stage, preparando-os para um commit. No entanto, se o pathspec (o padrão de caminho) fornecido não corresponde a nenhum arquivo, o comando falha e aborta o lote inteiro.

## Detalhes
Quando um pathspec inválido é usado com `git add`, o comando retorna um erro e não adiciona nenhum arquivo ao stage. Isso pode levar a problemas quando a cadeia de comandos subsequente envolve commits, pois apenas os arquivos que já estavam no stage serão incluídos no commit final.

## Próximos passos
Para evitar esse problema, é recomendável verificar o pathspec antes de executar `git add`. Use o comando `git diff --staged --stat` para conferir quais arquivos estão atualmente no stage e garantir que o pathspec seja válido.

## Conexões
- [[Design de Interface com Agente]]

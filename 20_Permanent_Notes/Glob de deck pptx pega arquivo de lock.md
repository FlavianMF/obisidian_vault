---
title: "Glob de deck pptx pega arquivo ~$ de lock"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "b7490094"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Glob de deck pptx pega arquivo ~$ de lock

## Contexto
Ao copiar decks PowerPoint usando o comando `glob`, é comum que o padrão glob casasse com arquivos temporários de trava do Office, identificados por `~$...pptx`. Isso resulta em erros ao tentar copiar os arquivos, pois o sistema considera que o alvo não é um diretório.

## Detalhes
O problema ocorre porque o glob padrão não distingue entre arquivos regulares e arquivos temporários de trava do Office. Para evitar esse erro, é necessário usar um prefixo específico para excluir os arquivos temporários de trava.

## Próximos passos
- Usar o prefixo `PNAAT*.pptx` ao realizar copias de decks PowerPoint para evitar a inclusão de arquivos temporários de trava.
- Documentar este comportamento em um guia interno para evitar erros futuros.

## Conexões
- [[Design de Interface com Agente]]

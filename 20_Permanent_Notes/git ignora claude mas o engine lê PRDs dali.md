---
title: "git ignora .claude/ mas o engine lê PRDs dali"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, obsidian_vault]
candidate_id: "e4b6af33"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git ignora .claude/ mas o engine lê PRDs dali

## Contexto
No projeto `obsidian_vault`, há um problema onde o diretório `.claude/` está listado no `.gitignore`, mas o nó `prd` espera encontrar arquivos PRD em `.claude/PRPs/prds/<slug>.prd.md`.

## Detalhes
- **Flows-editor**: O editor de fluxos espera que os arquivos PRD estejam localizados em `.claude/PRPs/prds/<slug>.prd.md`.
- **.gitignore**: O diretório `.claude/` está configurado para ser ignorado pelo Git, o que significa que qualquer arquivo ou subdiretório dentro dele não será versionado.

## Próximos passos
Para resolver este problema, é necessário adicionar o arquivo PRD ao repositório Git, mesmo que ele esteja ignorado. Isso pode ser feito usando o comando `git add -f .claude/PRPs/prds/<slug>.prd.md`.

## Conexões
- [[Design de Interface com Agente]]

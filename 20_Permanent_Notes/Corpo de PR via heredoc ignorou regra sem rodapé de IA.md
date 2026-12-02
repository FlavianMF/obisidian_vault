---
title: "Corpo de PR via heredoc ignorou regra sem rodapé de IA"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [github, pr, heredoc, rodapé de IA]
source_inbox: "7cc82189-corpo-de-pr-via-heredoc-ignorou-regra-sem-rodape-de-ia.md"
tier: "L2"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Corpo de PR via heredoc ignorou regra sem rodapé de IA

Ao montar gh pr create copiei o rodapé Generated with Claude Code do lembrete do harness, contra a regra global do usuário. Antes de gh pr create/commit, conferir o corpo contra a regra; corrigir com gh pr edit --body-file.

# Corpo de PR via heredoc ignorou regra sem rodapé de IA

## Contexto
Ao montar um Pull Request (PR) usando `gh pr create`, foi copiado o rodapé "Generated with Claude Code" do lembrete do harness, o que viola a regra global estabelecida pelo usuário.

## Detalhes
- **Regra violada**: A regra global proíbe o uso de rodapés automáticos em PRs.
- **Ação realizada**: O rodapé "Generated with Claude Code" foi incluído no corpo do PR.
- **Consequência**: O PR não atende à regra estabelecida.

## Próximos passos
- Antes de executar `gh pr create/commit`, verificar o corpo do PR contra as regras globais.
- Se necessário, corrigir o corpo do PR usando `gh pr edit --body-file`.

## Conexões
- [[Design de Interface com Agente]]

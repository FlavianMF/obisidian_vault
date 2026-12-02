---
title: "Trap EXIT com rm -r trava em PTY quando o tmp tem objetos git 0444"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-keen-moose-56702add76f3]
candidate_id: "ee9cf7df"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Trap EXIT com rm -r trava em PTY quando o tmp tem objetos git 0444

## Contexto
O problema ocorre quando se usa `rm -r` em um ambiente que tem um PTY (pseudo-terminal) e objetos git no diretório temporário (`/tmp`). O comando `rm -r` pergunta por arquivo somente-leitura, o que trava o teste até o timeout.

## Detalhes
- **Problema**: `rm -r` trava em PTY quando há objetos git no `/tmp`.
- **Causa**: O comando `rm -r` não pode excluir arquivos somente-leitura, e o PTY espera uma resposta.
- **Solução**: 
  1. Use `chmod -R u+w` antes do `rm -r` para garantir que todos os arquivos sejam graváveis.
  2. Feche o stdin no loop do `make test` usando `</dev/null`.

## Próximos passos
- Corrigir apenas os testes que criam repositórios git e causam a trava.
- Adicionar um novo teste na master para reintroduzir a trava e garantir a correção.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Commit parcial de arquivo com WIP do usuário: git apply --cached"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "5441398f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Commit parcial de arquivo com WIP do usuário: git apply --cached

## Contexto
O usuário deseja commitar apenas partes específicas de um arquivo que contém mudanças não commitadas. O objetivo é evitar a mistura de hunks (pedaços de código modificados) existentes.

## Detalhes
1. **Gere o diff do arquivo**: Primeiro, use `git diff` para obter a saída do diff do arquivo específico.
2. **Filtre o hunk desejado**: Identifique o hunk que deseja commitar e filtre-o da saída do diff.
3. **Aplicar o hunk filtrado**: Use `git apply --cached --recount` para aplicar apenas o hunk filtrado ao índice (staging area).
4. **Commitar**: Finalmente, comite as mudanças aplicadas.

## Próximos passos
- Verifique se o hunk foi aplicado corretamente.
- Confirme as mudanças com `git status` e `git diff --cached`.
- Realize o commit com `git commit -m "Mensagem descrevendo a mudança"`.

**Dica**: Escolha pontos de edição longe dos hunks existentes para evitar fundir hunks.

## Conexões
- [[Design de Interface com Agente]]

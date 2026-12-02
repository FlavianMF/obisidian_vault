---
title: "Dividir branch mista com git worktree + cherry-pick, sem stash"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, dotfiles]
candidate_id: "82687c03"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Dividir branch mista com git worktree + cherry-pick, sem stash

## Contexto
Quando você tem mudanças locais em uma branch que também é alterada pela branch alvo, pode ser desafiador manter essas alterações sem usar stash. Este padrão descreve um método para dividir a branch mista usando git worktree e cherry-pick.

## Detalhes
1. **Adicionar worktree**: Crie uma nova worktree com `git worktree add <caminho> <branch-alvo>`.
2. **Reset hard**: No worktree, reset para o estado da branch master com `git reset --hard master`.
3. **Cherry-pick por frente**: Realize o cherry-pick das mudanças locais na branch alvo.
4. **Separar commit misto**: Se necessário, use `cherry-pick -n` e `git checkout <sha> -- <arquivos>` para separar as mudanças.
5. **Finalizar cherry-pick**: Após resolver conflitos, complete o cherry-pick com `git commit -m "Mensagem"` (não use `-C` junto com `-m`) e `git cherry-pick --quit`.

## Próximos passos
- Testar o método em um ambiente de desenvolvimento.
- Documentar os passos para evitar erros futuros.
- Considerar a integração com workflows de CI/CD.

## Conexões
- [[Design de Interface com Agente]]

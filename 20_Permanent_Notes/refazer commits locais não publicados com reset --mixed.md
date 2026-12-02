---
title: "refazer commits locais não publicados com reset --mixed"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "535f3615"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# refazer commits locais não publicados com reset --mixed

# Refazer commits locais não publicados com reset --mixed

## Contexto
Quando você precisa corrigir agrupamentos de commits locais que ainda não foram enviados para o repositório remoto, pode usar o comando `git reset --mixed <base>`.

## Detalhes
1. **Comando**: `git reset --mixed <base>`
   - `<base>` é a commit hash da base do novo agrupamento.
   
2. **Efeito**:
   - A árvore de trabalho (working directory) e o índice (staging area) são redefinidos para o estado da commit `<base>`.
   - Os commits subsequentes não serão incluídos no novo agrupamento.

3. **Restaging**:
   - Depois de redefinir o estado, você pode restagear os arquivos que deseja incluir no novo commit.
   - Use `git add <file>` para restagear cada arquivo individualmente ou `git add .` para restagear todos os arquivos modificados.

## Próximos passos
- Verifique o estado atual do repositório com `git status`.
- Realize o novo commit com `git commit -m "Mensagem descrevendo a correção"`.
- Se necessário, force o push para o repositório remoto com `git push --force` (use com cautela, pois pode sobrescrever commits já enviados).

---

Nota: Esta nota foi criada automaticamente e não foi revisada por um humano.

## Conexões
- [[Design de Interface com Agente]]

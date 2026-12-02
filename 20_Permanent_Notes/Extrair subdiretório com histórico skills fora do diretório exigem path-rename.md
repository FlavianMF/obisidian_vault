---
title: "Extrair subdiretório com histórico: skills fora do diretório exigem path-rename"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, chore-flows-extraction-planning-5efe85b52dc2]
candidate_id: "e4f44ef0"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Extrair subdiretório com histórico: skills fora do diretório exigem path-rename

## Contexto
O processo de extrair um subdiretório com histórico usando `git-filter-repo` apresenta desafios quando os arquivos desejados estão localizados em subdiretórios diferentes.

## Detalhes
- **Problema**: `git-filter-repo` não vem instalado por padrão, e o `subdirectory-filter` só aceita um caminho de diretório.
- **Solução**: Para mover arquivos de `agents/flows` e as skills irmãs (`agents/skills/flow|phase`), é necessário usar a opção `--path múltiplo` junto com `--path-rename`.
- **Considerações**: Testes que leem o `install.sh` do repositório original podem quebrar após a extração.

## Próximos passos
1. Instalar `git-filter-repo`.
2. Executar o comando `git-filter-repo` com as opções `--path múltiplo` e `--path-rename` para mover os arquivos desejados.
3. Verificar se os testes que leem o `install.sh` funcionam corretamente após a extração.

## Conexões
- [[Design de Interface com Agente]]

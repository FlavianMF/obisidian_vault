---
title: "Instalador oficial de CLI de agente edita ~/.zshrc symlinkado do dotfiles"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-clever-badger-8f039df7bb39]
candidate_id: "80310b51"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Instalador oficial de CLI de agente edita ~/.zshrc symlinkado do dotfiles

## Contexto
O instalador oficial do Antigravity CLI (agy install) adiciona uma linha `export PATH` em ambos os arquivos `~/.zshrc` e `~/.bashrc`. No entanto, se `~/.zshrc` estiver linkado ao repositório de dotfiles, essa modificação suja o arquivo versionado.

## Detalhes
- **Arquivo afetado**: `~/.zshrc`
- **Modificação**: Adição de `export PATH`
- **Consequência**: Sujeita o arquivo versionado ao repositório

## Próximos passos
1. Reimplemente o processo de instalação, utilizando um manifest e SHA512 para garantir integridade.
2. Evite a modificação de `~/.zshrc` diretamente, optando por uma cópia localizada fora do repositório.
3. Pule o passo final da instalação que adiciona `export PATH`.

## Conexões
- [[Design de Interface com Agente]]

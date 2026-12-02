---
title: zsh não divide variável sem aspas: xargs no lugar de for/perl
type: trap
tags: [zsh, git, perl, xargs]
created: 2026-11-09
summary: Em zsh, files=$(git ls-files) passado sem aspas a perl -pi vira um único argumento (Can't open). Use git ls-files | xargs perl -pi ou arrays.
confidence: low
provenance: sb-nightly-triage
---

# zsh não divide variável sem aspas: xargs no lugar de for/perl

## Contexto
Em scripts zsh, é comum usar `git ls-files` para obter uma lista de arquivos. Quando essa lista é atribuída a uma variável e passada diretamente para um comando como `perl -pi`, ocorre um erro porque o zsh interpreta a lista como um único argumento.

## Detalhes
O problema ocorre porque, em zsh, a variável `files` contém todos os arquivos listados, sem espaços entre eles. Quando passada para `perl -pi`, o zsh interpreta isso como um único argumento, levando a um erro como "Can't open".

## Próximos passos
Para resolver esse problema, é recomendado usar `xargs` para passar os arquivos individualmente para `perl -pi`. Alternativamente, pode-se usar arrays em zsh para lidar com a lista de arquivos.

Exemplo usando `xargs`:
```zsh
git ls-files | xargs perl -pi -e 's/old/new/g'
```

Exemplo usando arrays:
```zsh
files=($(git ls-files))
for file in "${files[@]}"; do
  perl -pi -e 's/old/new/g' "$file"
done
```

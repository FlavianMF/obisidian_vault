---
title: "zsh nao divide variavel sem aspas: xargs no lugar de for/perl"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "7edc95e8"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# zsh nao divide variavel sem aspas: xargs no lugar de for/perl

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

## Conexões
- [[Design de Interface com Agente]]

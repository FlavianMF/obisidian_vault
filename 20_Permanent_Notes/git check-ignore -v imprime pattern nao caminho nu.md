---
title: "git check-ignore -v imprime pattern, nao caminho nu"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "faf343d8"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git check-ignore -v imprime pattern, nao caminho nu

# git check-ignore -v imprime pattern, não caminho

## Contexto
O comando `git check-ignore -v` é usado para verificar se um arquivo ou diretório está ignorado pelo Git. No entanto, a saída deste comando pode ser confusa, especialmente se o arquivo não está sendo ignorado.

## Detalhes
Quando você executa `git check-ignore -v <path>`, a saída esperada é algo como:
```
source:line:pattern<TAB>path
```
Onde `source` é o arquivo de configuração Git que contém o padrão de ignoração, `line` é a linha no arquivo de configuração onde o padrão está definido, `pattern` é o padrão de ignorância e `path` é o caminho do arquivo ou diretório.

Se a saída mostrar apenas o caminho, como:
```
path
```
Isso indica que a saída não veio do comando `git check-ignore -v`, e, portanto, não prova que o arquivo está sendo ignorado pelo Git. Isso pode levar a uma confusão, pois pode parecer que o arquivo está fora do controle do Git.

## Próximos passos
Para confirmar se um arquivo está sendo ignorado pelo Git, use o comando `git ls-files --error-unmatch <path>`. Se o arquivo estiver sendo ignorado, este comando não retornará nada. Se o arquivo não estiver sendo ignorado, ele retornará o caminho do arquivo.

Exemplo:
```sh
git ls-files --error-unmatch path/to/file
```
Se o arquivo estiver sendo ignorado, não haverá saída. Se o arquivo não estiver sendo ignorado, a saída será `path/to/file`.

## Conexões
- [[Design de Interface com Agente]]

---
title: "pkill -f dentro de comando do Bash mata a própria shell da ferramenta"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [bash, pkill, shell]
source_inbox: "2d158751-pkill-f-dentro-de-comando-do-bash-mata-a-propria-shell-da-fe.md"
tier: "L3"
score: 0.97
provenance: sb-nightly-triage
confidence: low
---

# pkill -f dentro de comando do Bash mata a própria shell da ferramenta

pkill -f 'padrão' casa a linha de comando do próprio Bash da ferramenta, que contém o padrão, e a sessão sai com 144. Guarde o PID com $! e use kill $PID, ou use um padrão que não apareça no comando.

# pkill -f dentro de comando do Bash mata a própria shell da ferramenta

## Contexto
O comando `pkill -f` é usado para matar processos baseados em uma correspondência de string na linha de comando. No entanto, se o padrão usado em `pkill -f` corresponde à própria linha de comando do Bash que está executando o comando, a sessão Bash é morta.

## Detalhes
Quando você executa `pkill -f 'padrão'` dentro de um script ou shell, o Bash interpreta a linha de comando como um processo a ser matado. Como o padrão corresponde à própria linha de comando do Bash, o próprio Bash é morto, resultando em um código de saída de 144.

### Exemplo
```bash
#!/bin/bash

# Este comando mata a própria shell
pkill -f 'bash'
```

## Próximos passos
- Use `kill $PID` ao invés de `pkill -f` para evitar matar a própria shell.
- Evite usar padrões que apareçam na linha de comando do Bash.
- Guarde o PID do processo com `$!` e use `kill $PID` para matar o processo corretamente.

## Conexões
- [[Design de Interface com Agente]]

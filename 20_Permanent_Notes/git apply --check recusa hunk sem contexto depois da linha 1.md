---
title: "git apply --check recusa hunk sem contexto depois da linha 1"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-vault]
candidate_id: "1e42e901"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git apply --check recusa hunk sem contexto depois da linha 1

## Contexto
O comando `git apply --check` é usado para verificar se um patch pode ser aplicado sem realmente aplicá-lo. No entanto, em versões do git anteriores a 2.43, o comportamento era diferente.

## Detalhes
No git 2.43, `git apply --check` recusa um hunk de inserção pura (`@@ -1,0 +2 @@`) logo depois da linha 1 de um arquivo com mais de uma linha. O patch é aceito em outras situações, como:
- Depois da linha 2 ou mais
- No fim do arquivo
- Em arquivos vazios
- Em `/dev/null`

## Próximos passos
Teste cada forma de patch gerado com `git apply --check` antes de confiar no formato.

## Conexões
- [[Design de Interface com Agente]]

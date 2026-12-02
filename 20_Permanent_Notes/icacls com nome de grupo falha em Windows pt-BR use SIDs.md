---
title: "icacls com nome de grupo falha em Windows pt-BR: use SIDs"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "477309c9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# icacls com nome de grupo falha em Windows pt-BR: use SIDs

## Contexto
No Windows, o comando `icacls` pode falhar ao tentar usar nomes de grupos locais como "Administradores" ou "Usuários" em sistemas configurados em português (pt-BR). Isso ocorre porque esses nomes não são reconhecidos na localidade pt-BR.

## Detalhes
Para contornar esse problema, é recomendável usar os Security Identifiers (SIDs) correspondentes ao grupo. Os SIDs para os grupos Administradores e Usuários em sistemas pt-BR são:

- Administradores: `S-1-5-32-544`
- Usuários: `S-1-5-18`

Além disso, é importante usar o parâmetro `-Out-Null` para suprimir mensagens de erro e verificar o código de saída usando `$LASTEXITCODE`. Isso garante que a ACL herdada seja aplicada corretamente.

## Próximos passos
1. Substituir os nomes de grupo locais por SIDs no comando `icacls`.
2. Adicionar `-Out-Null` ao comando para suprimir mensagens de erro.
3. Verificar o código de saída usando `$LASTEXITCODE`.
4. Agendar tarefas usando `Register-ScheduledTask` em vez de `schtasks /sd`, que depende da localidade.

---

## Conexões
- [[Design de Interface com Agente]]

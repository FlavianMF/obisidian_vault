---
title: "schtasks no WSL com caminho /mnt/c não roda elevado"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "eec227a4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# schtasks no WSL com caminho /mnt/c não roda elevado

## Contexto
No Windows Subsystem for Linux (WSL), ao tentar executar uma tarefa usando `schtasks` com o parâmetro `/tr` apontando para um caminho no sistema de arquivos do Windows (`/mnt/c`), a tarefa falha se não for executada com privilégios elevados.

## Detalhes
Ao criar uma tarefa agendada usando `schtasks`, se o caminho especificado no parâmetro `/tr` estiver localizado no sistema de arquivos do Windows (`/mnt/c`), a tarefa pode não funcionar corretamente se não for executada com privilégios elevados. Isso ocorre porque o WSL não tem permissão para acessar diretamente os caminhos do sistema de arquivos do Windows sem elevação.

## Próximos passos
Para resolver este problema, é necessário criar a tarefa agendada no script PowerShell elevado com `RunLevel Highest`. Isso garante que a tarefa tenha os privilégios necessários para acessar e executar com sucesso o caminho especificado no parâmetro `/tr`.

1. Abra um terminal PowerShell com privilégios elevados.
2. Use o comando `schtasks` para criar a tarefa agendada, especificando o caminho do sistema de arquivos do Windows (`/mnt/c`) e o parâmetro `RunLevel Highest`.

Exemplo de comando:
```powershell
schtasks /create /tn "MinhaTarefa" /tr "C:\caminho\para\script.bat" /sc once /st 12:00 /ru System /rl Highest
```

Substitua `"MinhaTarefa"` pelo nome da tarefa desejada, `"C:\caminho\para\script.bat"` pelo caminho do script que você deseja executar e `12:00` pela hora de execução desejada.

## Conexões
- [[Design de Interface com Agente]]

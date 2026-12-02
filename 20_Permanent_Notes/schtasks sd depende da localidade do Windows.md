---
title: "schtasks /sd depende da localidade do Windows"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "94a0c611"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# schtasks /sd depende da localidade do Windows

# Contexto

O comando `schtasks /sd` no Windows é usado para definir a data de desativação de uma tarefa agendada. No entanto, ele requer a data no formato `dd/MM/yyyy`, o que pode causar problemas em sistemas onde a localidade está configurada para outro formato.

# Detalhes

- **Comando Inválido**: Quando o formato da data é inválido ou não é `dd/MM/yyyy`, o comando `schtasks /sd` falha.
- **Alternativa**: Para evitar problemas de localidade, é recomendável usar o PowerShell cmdlet `Register-ScheduledTask` com `New-ScheduledTaskTrigger -Once -At`. Este método não depende da localidade do sistema e permite especificar a data em qualquer formato válido.

# Próximos Passos

- **Verificar Localidade**: Antes de usar `schtasks /sd`, verifique a localidade do sistema usando `Get-WinSystemLocale`.
- **Usar PowerShell**: Para agendar tarefas de forma independente da localidade, use o PowerShell cmdlet `Register-ScheduledTask` com `New-ScheduledTaskTrigger -Once -At`.

# Armadilhas

- **Formato de Data Inválido**: Usar `schtasks /sd` com um formato de data inválido resulta em falha do comando.
- **Dependência da Localidade**: O uso de `schtasks /sd` pode causar problemas em sistemas com localidades configuradas para outros formatos.

## Conexões
- [[Design de Interface com Agente]]

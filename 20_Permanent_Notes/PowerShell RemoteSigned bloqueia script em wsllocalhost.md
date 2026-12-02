---
title: "PowerShell RemoteSigned bloqueia script em \\\\wsl.localhost"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "1df3c9fc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# PowerShell RemoteSigned bloqueia script em \\wsl.localhost

# PowerShell RemoteSigned bloqueia script em \\\\wsl.localhost

## Contexto
O problema ocorre quando um script PowerShell é executado a partir de um caminho UNC (`\\\\wsl.localhost`) no Windows Subsystem for Linux (WSL). O PowerShell RemoteSigned executa scripts que são assinados por um autor confiável ou que são criados localmente, mas bloqueia scripts provenientes de locais remotos.

## Detalhes
- **Causa**: O caminho UNC é considerado uma origem remota, o que exige que o script esteja assinado.
- **Soluções**:
  - Copie o script para um disco local e execute `Unblock-File` no arquivo.
  - Execute o script temporariamente com a política de execução bypass: `powershell -ExecutionPolicy Bypass -File <caminho_do_script>`
- **Recomendação**: Evite usar `Set-ExecutionPolicy Unrestricted`, pois isso desativa todas as verificações de segurança.

## Próximos passos
- Verificar se o script pode ser assinado digitalmente.
- Testar a execução do script após a assinatura.
- Documentar o processo para futuras referências.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

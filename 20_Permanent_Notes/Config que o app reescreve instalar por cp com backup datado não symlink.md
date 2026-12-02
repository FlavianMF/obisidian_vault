---
title: "Config que o app reescreve: instalar por cp com backup datado, não symlink"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, feat-traycer-context-sharing]
candidate_id: "0d4afb85"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Config que o app reescreve: instalar por cp com backup datado, não symlink

## Contexto
O app dono pode reescrever certos arquivos (ex.: ~/.traycer/agent-selection-guide.md) que são versionados no repositório. A instalação desses arquivos é feita usando o comando `cp`, com a opção `--dry-run` para evitar alterações indesejadas.

## Detalhes
- **Arquivo Versionado**: O arquivo é mantido no repositório, garantindo consistência entre as instalações.
- **Instalação por `cp`**: O arquivo é copiado para o destino desejado usando `cp`.
- **Backup Datado**: Se o destino já existir ou for um symlink, um backup datado é criado com a extensão `.bak.YYYYMMDD-HHMMSS`, onde `YYYYMMDD-HHMMSS` é a data e hora atual.
- **Idempotência**: O processo é idempotente, garantindo que múltiplas execuções não causem alterações adicionais.
- **Script Sem Rede**: Um script irmão sem rede é usado para evitar a dependência de downloads do AppImage.

## Próximos Passos
- Implementar o script de instalação.
- Testar a funcionalidade em diferentes cenários (arquivo existente, symlink, arquivo inexistente).
- Documentar o processo de instalação.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Config de harness reescrita em runtime: merge com jq, não symlink"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-clever-badger-8f039df7bb39]
candidate_id: "179d3807"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Config de harness reescrita em runtime: merge com jq, não symlink

## Contexto
O projeto `traycer-clever-badger-8f039df7bb39` utiliza a CLI para reescrever os arquivos `mcp_config.json` e `settings.json` do agy. O processo de reescrita é realizado por um script chamado `render_config.sh`.

## Detalhes
O `render_config.sh` realiza um merge idempotente entre o arquivo base e as configurações específicas da máquina. A prioridade é dada ao arquivo base, e as chaves específicas da máquina são mantidas. Arrays de permissões são unidos, garantindo que não haja duplicatas.

O script recusa JSON inválido, garantindo a consistência dos dados. Além disso, os binários embutem a documentação, revelando caminhos como `~/.gemini/config` e o esquema de hooks.

## Próximos passos
- Verificar se há possíveis conflitos entre diferentes ambientes.
- Testar a robustez do merge idempotente em diferentes cenários.
- Documentar completamente o processo de reescrita de configurações.

## Conexões
- [[Design de Interface com Agente]]

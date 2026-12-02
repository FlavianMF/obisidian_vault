---
title: "Checagem de árvore suja do PR bloqueia por arquivo fora de escopo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "989837c5"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Checagem de árvore suja do PR bloqueia por arquivo fora de escopo

## Contexto
No projeto `traycer-stellar-beaver-475de3cf1b9e`, durante a fase pr do ecc-dev, ocorre uma verificação que impede o progresso do PR se houver alterações sem commit em arquivos fora do diretório `.claude/PRPs`. Especificamente, um arquivo de operador (`flows/ecc-dev.yaml`) que não está relacionado com a branch atual requer uma decisão explícita antes de prosseguir com o PR.

## Detalhes
- **Projeto**: traycer-stellar-beaver-475de3cf1b9e
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: 85b0c6ad-53ca-40a4-af7d-d5cf93043801

## Próximos passos
- Revisar a necessidade de manter o arquivo `flows/ecc-dev.yaml` fora do escopo da branch.
- Discutir com a equipe se a verificação deve ser relaxada ou se a adição de um commit é necessária para evitar bloqueios.
- Documentar a decisão tomada para futuras referências.

## Conexões
- [[Design de Interface com Agente]]

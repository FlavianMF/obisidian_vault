---
title: "Traycer CLI fora do agente exige TRAYCER_EPIC_ID e TRAYCER_AGENT_ID"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, harness2]
candidate_id: "2fc4d26f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Traycer CLI fora do agente exige TRAYCER_EPIC_ID e TRAYCER_AGENT_ID

## Contexto
O problema ocorre quando o CLI traycer agent/* é executado fora do contexto do agente, resultando em uma falha com o código de retorno `E_INVALID_ARGUMENT` (rc=0). Este erro ocorre porque o CLI requer duas variáveis de ambiente: `TRAYCER_EPIC_ID` e `TRAYCER_AGENT_ID`.

## Detalhes
- **Projeto**: harness2
- **Origem**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: [47e65bb1-9d35-49db-87d1-0f5ac10bb2f6]

## Armadilhas
- O shell `traycer_run_shell` não possui as variáveis de ambiente necessárias.
- A falha de provedor deixa um notice no transcript, indicando que o arquivo de resposta é necessário.

## Próximos passos
- Verificar se o shell `traycer_run_shell` pode ser configurado para incluir as variáveis de ambiente necessárias.
- Implementar uma verificação para garantir que as variáveis de ambiente estejam presentes antes de executar o CLI traycer agent/*.
- Criar um arquivo de resposta padrão para lidar com a falha de provedor.

## Conexões
- [[Design de Interface com Agente]]

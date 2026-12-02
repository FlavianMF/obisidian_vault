---
title: "Codex ignora sandbox_mode em arquivo de agente"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [codex, agent, sandbox_mode]
source_inbox: "8f4e7f3a-codex-ignora-sandbox-mode-em-arquivo-de-agente.md"
tier: "L3"
score: 0.717
provenance: sb-nightly-triage
confidence: low
---

# Codex ignora sandbox_mode em arquivo de agente

Em .codex/agents/*.toml, sandbox_mode, approval_policy, model_provider e mcp_servers não sobrescrevem o pai. O subagente herda o sandbox da sessão.

# Codex ignora sandbox_mode em arquivo de agente

## Contexto
O problema descrito ocorre no arquivo de configuração do agente `.codex/agents/*.toml`. Especificamente, os parâmetros `sandbox_mode`, `approval_policy`, `model_provider` e `mcp_servers` não são sobrescritos pelo valor definido no arquivo do agente. Em vez disso, o subagente herda o valor de `sandbox_mode` da sessão em que está sendo executado.

## Detalhes
- **Arquivo**: `.codex/agents/*.toml`
- **Parâmetros afetados**: `sandbox_mode`, `approval_policy`, `model_provider`, `mcp_servers`
- **Efeito**: O subagente herda o valor de `sandbox_mode` da sessão, ignorando o valor definido no arquivo do agente.

## Próximos passos
1. Verificar a implementação da herança de parâmetros no código do Codex.
2. Atualizar a documentação para refletir o comportamento atual.
3. Implementar uma solução para garantir que os parâmetros sejam sobrescritos corretamente no arquivo do agente.

## Conexões
- [[Design de Interface com Agente]]

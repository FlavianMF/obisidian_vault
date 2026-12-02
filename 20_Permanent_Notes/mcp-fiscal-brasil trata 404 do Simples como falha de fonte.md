---
title: "mcp-fiscal-brasil trata 404 do Simples como falha de fonte"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, pack-cnpj]
candidate_id: "27ccc538"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# mcp-fiscal-brasil trata 404 do Simples como falha de fonte

## Contexto
A API do Brasil (`BrasilAPI`) retorna um `404 Not Found` para empresas que não optaram pelo Simples Nacional. O módulo `risk_score_supplier` registra `compliance_source_failed` e pontua apenas pelo cadastro da empresa.

## Detalhes
- **Projeto**: pack-cnpj
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: f124b17e-07dc-4c98-9540-57de15eece80

## Armadilhas
- **Interpretação Incorreta**: A API retornando `404` pode ser mal interpretada como um erro interno, quando na verdade indica que a empresa não optou pelo Simples.
- **Pontuação Inadequada**: O módulo `risk_score_supplier` apenas pontua pelo cadastro da empresa, ignorando o contexto do Simples Nacional.

## Próximos Passos
- Revisar a lógica de interpretação da resposta da API para distinguir entre `404` e outros erros.
- Atualizar a pontuação do `risk_score_supplier` para refletir corretamente o status da empresa em relação ao Simples Nacional.

## Conexões
- [[Design de Interface com Agente]]

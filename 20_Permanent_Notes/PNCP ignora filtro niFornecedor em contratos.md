---
title: "PNCP ignora filtro niFornecedor em /contratos"
type: trap
created: 2026-11-21
moc: "Mestrado_ITA"
tags: [trap, projetos_pesquisa]
candidate_id: "2692cd63"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# PNCP ignora filtro niFornecedor em /contratos

## Contexto
O problema descrito é que a API PNCP (Portal Nacional de Contratos Públicos) não está aplicando o filtro `niFornecedor` corretamente, retornando 1,75 milhões de registros de outros CNPJs.

## Detalhes
- **API Invocada**: `/contratos`
- **Problema**: Filtro `niFornecedor` não é aplicado.
- **Efeito**: Retorna registros de múltiplos CNPJs, incluindo aqueles que não devem estar presentes.
- **Solução Alternativa**: Usar a API `/api-de-dados/contratos/cpf-cnpj` do Portal da Transparência, que exige uma chave de API e retorna contratos específicos por CPF ou CNPJ.

## Próximos Passos
1. Verificar se a chave de API para o Portal da Transparência está disponível e configurada corretamente.
2. Implementar a chamada à API `/api-de-dados/contratos/cpf-cnpj` em vez de `/contratos`.
3. Testar a nova implementação para garantir que os filtros estão sendo aplicados corretamente.

## Conexões
- [[Mestrado_ITA]]

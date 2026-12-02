---
title: "DataJud API pública não busca por CNPJ"
type: trap
created: 2026-11-21
moc: "Mestrado_ITA"
tags: [trap, projetos_pesquisa]
candidate_id: "b0c92fa4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# DataJud API pública não busca por CNPJ

## Contexto
A API pública do DataJud, utilizada para acessar informações judiciais, apresenta uma limitação significativa. Ela não permite consultas específicas por CNPJ, o que limita sua utilidade para muitos usuários.

## Detalhes
- **Problema**: A consulta à API DataJud sem filtro específico (como CNPJ) retorna um erro 504 Gateway Timeout.
- **Limitação**: O índice retornado pela API contém apenas informações como `numeroProcesso`, `classe`, `assuntos`, `tribunal` e `movimentos`, sem detalhes sobre as partes envolvidas ou documentos associados.
- **Chave Pública Variável**: A chave pública usada na consulta à API pode mudar, o que requer a leitura da wiki do CNJ a cada execução para obter a chave atual.

## Próximos Passos
1. **Verificar Chave Pública**: Consultar a wiki do CNJ para obter a chave pública atual.
2. **Testar Consulta**: Realizar uma consulta com filtro por CNPJ usando a chave pública obtida.
3. **Documentação**: Atualizar a documentação do projeto `projetos_pesquisa` com informações sobre as limitações da API e como superá-las.

## Conexões
- [[Mestrado_ITA]]

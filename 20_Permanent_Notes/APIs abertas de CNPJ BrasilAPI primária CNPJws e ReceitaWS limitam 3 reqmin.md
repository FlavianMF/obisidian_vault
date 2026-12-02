---
title: "APIs abertas de CNPJ: BrasilAPI primária, CNPJ.ws e ReceitaWS limitam 3 req/min"
type: pattern
created: 2026-11-21
moc: "Mestrado_ITA"
tags: [pattern, projetos_pesquisa]
candidate_id: "d1f8a519"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# APIs abertas de CNPJ: BrasilAPI primária, CNPJ.ws e ReceitaWS limitam 3 req/min

## Contexto
Existem várias APIs abertas disponíveis para acessar informações do Cadastro Nacional da Pessoa Jurídica (CNPJ) no Brasil. Essas APIs incluem BrasilAPI, Minha Receita e OpenCNPJ.

## Detalhes
- **BrasilAPI**: Respondeu com 200 OK sem a necessidade de chave ou cabeçalho de limite.
- **Minha Receita**: Respondeu com 200 OK sem a necessidade de chave ou cabeçalho de limite.
- **OpenCNPJ**: Respondeu com 200 OK sem a necessidade de chave ou cabeçalho de limite.
- **CNPJ.ws**: É uma API pública que limita as requisições a 3 por minuto.
- **ReceitaWS**: Limita as requisições a 3 por minuto.

## Próximos passos
- Verifique a proveniência do pacote npm `mcp-cnpj-intelligence`, pois ele aponta para outro dono.
- Considere usar o curl diretamente para acessar as APIs, em vez de MCP de terceiros, para evitar problemas de autenticação e limites de requisição.

## Conexões
- [[Mestrado_ITA]]

---
title: "Pack CNPJ: curl em APIs abertas em vez de MCP de terceiros"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, pack-cnpj]
candidate_id: "e845cd34"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Pack CNPJ: curl em APIs abertas em vez de MCP de terceiros

# Contexto
O projeto `pack-cnpj` requer a integração com serviços de consulta de CNPJ. Foi identificado 10 candidatos, incluindo MCPs de terceiros e bibliotecas open-source.

# Detalhes
- **mcp-fiscal-brasil 0.5.1**: Instalado, mas com licença indefinida.
- **mcp-cnpj-intelligence**: Origem divergente, sem benefícios sobre curl.
- **curl**: Utilizado em APIs abertas, limitado a 3 requisições por minuto.

# Próximos passos
- Investigar possíveis soluções alternativas para aumentar o limite de requisições.
- Avaliar a viabilidade de usar bibliotecas open-source alternativas.
- Documentar a decisão e as razões para a escolha de curl.

## Conexões
- [[Design de Interface com Agente]]

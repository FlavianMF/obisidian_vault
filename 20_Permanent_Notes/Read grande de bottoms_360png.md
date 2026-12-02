---
title: "Read grande de bottoms_360.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo-ev]
candidate_id: "d07e85bb"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de bottoms_360.png

# Contexto
O padrão descrito aqui trata da leitura de arquivos grandes, especificamente `bottoms_360.png`, que devolveu um volume significativo de dados em uma única solicitação. Este comportamento pode levar a problemas de desempenho e uso excessivo de memória.

# Detalhes
- **Arquivo**: bottoms_360.png
- **Tamanho de resposta**: ~141 mil caracteres
- **Solução sugerida**: Antes de ler o arquivo, buscar e ler apenas o trecho necessário (usando offset e limit) para manter o contexto pequeno.

# Próximos passos
- Implementar a leitura do arquivo em partes usando offset e limit.
- Testar a implementação para garantir que o desempenho e uso de memória sejam otimizados.
- Documentar o processo e as considerações técnicas envolvidas.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Deck HTML com Google Fonts cai para Arial sem rede no evento"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, iot-com-genai]
candidate_id: "47cd57f4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Deck HTML com Google Fonts cai para Arial sem rede no evento

## Contexto
O deck `iot-com-genai` utiliza fontes externas do Google Fonts (Bebas Neue, Montserrat e JetBrains Mono) para sua apresentação. No entanto, a tipografia padrão reverts para Arial e Impact quando o dispositivo não tem conexão com a internet.

## Detalhes
- **Projeto**: iot-com-genai
- **Tipografia externa**: Bebas Neue, Montserrat, JetBrains Mono
- **Origem**: agent

## Armadilhas
- **Sem conexão com a internet**: A tipografia do deck cai para Arial e Impact.
- **Desempenho**: Possível lentidão na carregamento das fontes externas.

## Próximos passos
- Embutir as fontes em base64 ou em arquivos locais no projeto `iot-com-genai`.
- Testar a apresentação offline para garantir que a tipografia permaneça consistente.

## Conexões
- [[Design de Interface com Agente]]

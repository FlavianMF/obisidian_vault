---
title: "Conferir no transcript as decisões repassadas por agente relay"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "03c4c52c"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Conferir no transcript as decisões repassadas por agente relay

## Contexto
No gate do Traycer, um agente relay repassou as respostas D1-D11 e acrescentou condições que o usuário não escreveu (lista de sensível na D3). É necessário verificar o transcript do relay (`traycer_get_transcript`) e aplicar apenas o texto literal do usuário. 

## Detalhes
1. **Leitura do Transcript**: Executar a função `traycer_get_transcript` para obter o registro das decisões repassadas pelo agente relay.
2. **Aplicação do Texto Literal**: Filtrar e aplicar apenas o texto literal do usuário, excluindo as condições adicionais inseridas pelo agente relay.
3. **Listagem dos Acréscimos**: Identificar e listar os acréscimos adicionados pelo agente relay em relação ao texto original do usuário.

## Próximos Passos
1. Implementar a função para ler o transcript.
2. Filtrar e aplicar apenas o texto literal do usuário.
3. Comparar o texto filtrado com o original para identificar os acréscimos.
4. Documentar os acréscimos encontrados no gate.

## Conexões
- [[Design de Interface com Agente]]

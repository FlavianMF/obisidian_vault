---
title: "Trava de envio único só em estado local some ao trocar de nó"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "1d259d9f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Trava de envio único só em estado local some ao trocar de nó

## Contexto
O problema ocorre em um componente React que usa `useState` para controlar o estado de "já enviado". Este estado é perdido quando o componente é desmontado, recarregado ou quando a aba é alterada. O problema é mais grave porque o servidor não guarda o estado, o que significa que a trava de envio única é perdida.

## Detalhes
O estado de "já enviado" é armazenado em `useState`, mas ao desmontar o componente, este estado é perdido. Isso resulta em que o usuário possa enviar o mesmo formulário mais de uma vez. Para resolver isso, a trava de envio única deve ser persistida em `sessionStorage`. A chave de armazenamento deve incluir informações únicas para evitar conflitos entre diferentes runs, nós e filhos.

## Próximos passos
1. Persistir o estado de "já enviado" em `sessionStorage`, usando uma chave única que inclua run, nó e id do filho.
2. Testar a remontagem do componente para garantir que o estado persistido seja recuperado corretamente.
3. Verificar se o problema persiste ao trocar de aba ou recarregar a página.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

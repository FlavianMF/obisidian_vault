---
title: "Preflight de autobuild com saída mascarada e varredura de chave"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "e7694200"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Preflight de autobuild com saída mascarada e varredura de chave

## Contexto
O processo de preflight no Passo B envolve a execução de comandos `make`, registro dos resultados, máscaração de chaves sensíveis (JWT, `sb_secret_`, `sb_publishable_`) e varredura para garantir que não haja vazamento dessas informações.

## Detalhes
- **Passo B**: Execução de comandos `make`.
- **Registro**: Gravação do exit status, tempo de execução e saída dos comandos.
- **Máscaração**: Utilização de `sed` para mascarar JWT, `sb_secret_` e `sb_publishable_` na saída.
- **Varredura**: Confirmação de zero vazamento dessas informações através de um processo de verificação (`rg`).
- **Prevenção de vazamento**: Evita a gravação da saída crua do comando `supabase start`.

## Próximos passos
- Revisar a eficácia da máscaração.
- Validar a precisão da varredura para detectar vazamentos.
- Considerar a implementação de logs adicionais para monitoramento.

## Conexões
- [[Design de Interface com Agente]]

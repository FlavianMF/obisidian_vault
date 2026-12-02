---
title: "traycer_get_provider_profile_rate_limits dá o 7 dias como fração"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, prd2-2-auth]
candidate_id: "20f8f82d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# traycer_get_provider_profile_rate_limits dá o 7 dias como fração

## Contexto
O problema ocorreu durante a execução da função `traycer_get_provider_profile_rate_limits` para obter os limites de taxa do perfil do claude Pro. Após um reset, foi observado que o valor de `usedPercent` para os 7 dias veio como uma fração (0,82 = 82%), enquanto o valor para as 5 horas foi apresentado como um percentual.

## Detalhes
- **Valor observado**: 0,82 (fração)
- **Valor esperado**: 82% (percentual)
- **Efeito colateral**: Atraso na pausa por cota em horas devido à interpretação incorreta do valor.
- **Condição para tratamento**: Se o valor for menor que 1, trate-o como uma fração.

## Armadilhas
- **Interpretação incorreta dos valores**: O sistema pode interpretar incorretamente valores menores que 1 como porcentagens, levando a erros na lógica de cota.
- **Falta de consistência**: A mistura de representações de frações e percentuais pode causar confusão e erros.

## Próximos passos
- Revisar a lógica de interpretação dos valores de `usedPercent` para garantir consistência entre diferentes períodos.
- Adicionar uma verificação adicional para tratar valores menores que 1 como frações.
- Realizar testes adicionais para validar o comportamento corrigido da função.

## Conexões
- [[Design de Interface com Agente]]

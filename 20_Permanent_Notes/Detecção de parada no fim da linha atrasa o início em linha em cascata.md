---
title: "Detecção de parada no fim da linha atrasa o início em linha em cascata"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "d4ddb954"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Detecção de parada no fim da linha atrasa o início em linha em cascata

## Contexto
Na produção de caixas, a detecção de paradas é crucial para evitar atrasos no fluxo de linha. Quando a referência de parada é baseada no fluxo de caixas no fim da linha (totem), ocorre um atraso no início marcado, que pode levar a perdas significativas.

## Detalhes
- **Problema**: O início marcado chega depois da parada da máquina de origem, pelo tempo de trânsito.
- **Meta**: Erro de início ≤ 5 s contra a referência falha mesmo com o sensor certo.
- **Caso**: Juá, P1 paradas e OEE, 2026-10-29.

## Armadilhas
- **Sensor incorreto**: A utilização de um sensor não confiável pode levar a erros maiores.
- **Configuração incorreta**: A configuração do sistema de detecção de paradas pode estar incorreta, resultando em atrasos.

## Próximos passos
1. **Validar sensor**: Verificar se o sensor está funcionando corretamente e ajustar se necessário.
2. **Ajustar configuração**: Revisar a configuração do sistema de detecção de paradas para garantir que esteja alinhada com a referência correta.
3. **Monitorar resultados**: Implementar um monitoramento contínuo para verificar se os atrasos foram reduzidos conforme esperado.

## Conexões
- [[Design de Interface com Agente]]

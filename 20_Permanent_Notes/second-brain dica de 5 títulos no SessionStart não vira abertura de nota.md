---
title: "second-brain: dica de 5 títulos no SessionStart não vira abertura de nota"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, obsidian_vault]
candidate_id: "4e6ed299"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# second-brain: dica de 5 títulos no SessionStart não vira abertura de nota

## Contexto
O candidato relata uma situação onde 5 sessões abriram nota via Read, mas nenhuma das notas abertas estava entre as injetadas. O hint por prompt em shadow emitiria em 1,5% dos prompts. O hook .opened só conta Read, não rg/cat via Bash, então o uso real é subestimado.

## Detalhes
- **Medição**: 2104 sessões (28/10 a 05/11)
- **Sessões que abriram nota via Read**: 5
- **Injetadas**: Nenhuma das notas abertas estava entre as injetadas
- **Hint por prompt em shadow**: 1,5% dos prompts
- **Hook .opened**: Conta apenas Read, não rg/cat via Bash

## Armadilhas
- O uso real do hook .opened é subestimado, pois não conta rg/cat via Bash.
- O hint por prompt em shadow é raro, o que pode levar a confusão.

## Próximos passos
- Revisar a implementação do hook .opened para incluir rg/cat via Bash.
- Investigar a causa das 5 sessões que abriram nota via Read, mas não estavam entre as injetadas.
- Aumentar a frequência de prompts para o hint em shadow, se necessário.

## Conexões
- [[Design de Interface com Agente]]

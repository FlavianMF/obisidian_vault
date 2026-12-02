---
title: "Deck Kaizen e spec divergem na referência do CTQ de projeto"
type: trap
created: 2026-11-21
moc: "Kaizen e Melhoria Contínua"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "67fa9b35"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Deck Kaizen e spec divergem na referência do CTQ de projeto

# Contexto
O projeto "traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5" enfrenta uma divergência entre o método de referência do CTQ (Características, Qualidades e Quantidades) usado no deck Kaizen e a especificação documentada em "spec empresa-01-jua.md".

# Detalhes
- **Deck Juá**: Utiliza o totem como referência para medir o CTQ, seguindo a regra de Concordância com o totem.
- **Spec empresa-01-jua.md**: Emprega observação cronometrada para medir o CTQ.

# Armadilhas
- **Falso Alarme**: O totem só registra paradas >= 5 min, o que pode levar a falso alarme contra o totem. Isso pode ser um erro do totem em vez de uma condição real.
- **Esquecimento Operador**: O operador pode esquecer de confirmar a parada, resultando em dados imprecisos.

# Próximos Passos
- Defina a regra de não confirma antes de medir o equilíbrio para evitar falso alarme.
- Reavaliar a consistência entre o método de referência do CTQ no deck Kaizen e a especificação documentada.

## Conexões
- [[Kaizen e Melhoria Contínua]]

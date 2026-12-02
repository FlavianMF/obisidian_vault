---
title: "Otimizar harness de autobuild entre sprints, nunca na rodada"
type: decision
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, decision, metodo]
source_inbox: "430f11ad-otimizar-harness-de-autobuild-entre-sprints-nunca-na-rodada.md"
tier: "L3"
score: 0.853
provenance: sb-nightly-triage
confidence: low
---

# Otimizar harness de autobuild entre sprints, nunca na rodada

No loop Generator/Evaluator, o otimizador de harness atua na fronteira do sprint e só no lado do Generator. Evaluator, rubrica e inegociáveis ficam congelados, senão o otimizador aprende a afrouxar a barra. A troca de agente por contexto carrega a versão nova sem custo extra.

---
title: Otimizar harness de autobuild entre sprints, nunca na rodada
type: decision
tags: [metodo, otimização, autobuild, sprint]
created: 2026-11-09
summary: No loop Generator/Evaluator, o otimizador de harness atua na fronteira do sprint e só no lado do Generator. Evaluator, rubrica e inegociáveis ficam congelados, senão o otimizador aprende a afrouxar a barra. A troca de agente por contexto carrega a versão nova sem custo extra.
confidence: low

## Contexto
No loop Generator/Evaluator, o otimizador de harness atua na fronteira do sprint e só no lado do Generator. Evaluator, rubrica e inegociáveis ficam congelados, senão o otimizador aprende a afrouxar a barra.

## Detalhes
A troca de agente por contexto carrega a versão nova sem custo extra. Isso permite que o otimizador continue a atuar na fronteira do sprint, mas com a versão mais recente do harness.

## Próximos passos
- Implementar a troca de agente por contexto.
- Testar a implementação em um sprint simulado.
- Avaliar os resultados e ajustar conforme necessário.

## Conexões
- [[Design de Interface com Agente]]

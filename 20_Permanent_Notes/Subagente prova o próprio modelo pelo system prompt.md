---
title: "Subagente prova o próprio modelo pelo system prompt"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-dotfiles-cosmic-ocelot-adaf5d0bc664]
candidate_id: "da9c2014"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Subagente prova o próprio modelo pelo system prompt

## Contexto
Para validar a capacidade do subagente de provar seu próprio modelo, foi criado um teste específico. O objetivo era verificar se o model definido no frontmatter do agente vence a variável `CLAUDE_CODE_SUBAGENT_MODEL`.

## Detalhes
O teste foi realizado chamando o Agent sem especificar um model e solicitando que ele retorne a frase "You are powered by the model named" do seu system prompt. O resultado do teste foi registrado em 2026-10-29.

## Próximos passos
- Documentar os resultados do teste.
- Analisar as implicações da vitória do model haiku do git-ops sobre a variável sonnet.
- Explorar possíveis aplicações práticas desse resultado.

## Conexões
- [[Design de Interface com Agente]]

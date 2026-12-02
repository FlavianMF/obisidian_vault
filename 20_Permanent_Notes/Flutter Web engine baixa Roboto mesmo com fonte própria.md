---
title: "Flutter Web engine baixa Roboto mesmo com fonte própria"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "259a2989"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web engine baixa Roboto mesmo com fonte própria

## Contexto
O problema ocorre no Flutter Web quando se tenta usar uma fonte personalizada, mas o engine do Flutter Web continua a baixar a fonte Roboto, mesmo que uma fonte alternativa esteja especificada.

## Detalhes
- **Problema**: O Flutter Web engine pede a fonte Roboto, independentemente da fonte personalizada declarada no `pubspec.yaml`.
- **Solução provisória**: Criar um arquivo TTF de stub de aproximadamente 1 KB e adicionar à pasta `assets/fonts` do projeto.
- **Observação**: Em Dart, const list não pode ler campo de outra const de classe. É necessário gerar literais para contornar este problema.

## Próximos passos
- Verificar se a solução provisória resolve o problema em todos os cenários.
- Investigar como lidar com const list em Dart para evitar problemas futuros.
- Documentar o problema e a solução para futuras referências.

## Conexões
- [[Design de Interface com Agente]]

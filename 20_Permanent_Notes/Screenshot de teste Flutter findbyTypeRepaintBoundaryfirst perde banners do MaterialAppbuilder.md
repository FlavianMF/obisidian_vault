---
title: "Screenshot de teste Flutter: find.byType(RepaintBoundary).first perde banners do MaterialApp.builder"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "c29de680"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Screenshot de teste Flutter: find.byType(RepaintBoundary).first perde banners do MaterialApp.builder

## Contexto
Durante a criação de um screenshot de teste Flutter, foi observado que o primeiro `RepaintBoundary` encontrado usando `find.byType(RepaintBoundary).first` não capturava corretamente os banners definidos no `MaterialApp.builder`.

## Detalhes
- **Problema**: O `RepaintBoundary` encontrado não incluía os banners do `MaterialApp.builder`.
- **Causa**: O `RepaintBoundary` estava localizado dentro da rota, o que limitava a captura àquele segmento específico.
- **Solução**: Envolver o app inteiro em um `RepaintBoundary` usando um `GlobalKey` para garantir que toda a interface seja capturada.

## Próximos passos
1. Implementar a solução sugerida, envolvendo o app em um `RepaintBoundary` com `GlobalKey`.
2. Re-executar os testes de screenshot para verificar se o problema foi resolvido.
3. Documentar a solução para futuras referências.

## Conexões
- [[Design de Interface com Agente]]

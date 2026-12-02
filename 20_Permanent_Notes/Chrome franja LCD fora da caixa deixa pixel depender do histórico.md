---
title: "Chrome: franja LCD fora da caixa deixa pixel depender do histórico"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, .deck-engine-autobuild]
candidate_id: "e4d950c7"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Chrome: franja LCD fora da caixa deixa pixel depender do histórico

## Contexto
Ao avaliar o N1 (seek = navegação) do deck-engine, foi identificado um comportamento inesperado no Chrome headless. A franja do antialiasing LCD de um glifo encostado na borda da caixa cai fora do retângulo invalidado.

## Detalhes
- **Problema**: Screenshot por elemento varia 1 px conforme a ordem de repinturas.
- **Reprodução**: O problema ocorre em Chrome headless, mas não em versões interativas do navegador.
- **Correção**: A adição de `will-change: transform` no contêiner força o antialiasing em cinza, resolvendo o problema.

## Próximos passos
- Validar a correção em diferentes ambientes e versões do Chrome.
- Documentar o problema e a correção para futuras referências.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Foco de widget por Tab/clique prende navegação quando Esc só olha o estado lógico"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [deck-engine, widget-focus, navigation, keydown-capture]
source_inbox: "e9094ef7-foco-de-widget-por-tab-clique-prende-navegacao-quando-esc-so.md"
tier: "L3"
score: 0.927
provenance: sb-nightly-triage
confidence: low
---

# Foco de widget por Tab/clique prende navegação quando Esc só olha o estado lógico

Em engine de deck com foco de widget, Esc que só age com focus='widget' falha quando o foco DOM entra por Tab, clique, autofocus ou input de mount que lançou. Derive o foco de focusin/focusout e libere no Esc qualquer activeElement dentro de [data-widget]. Registre o keydown em captura no window antes dos widgets.

# Foco de widget por Tab/clique prende navegação quando Esc só olha o estado lógico

## Contexto
Em uma engine de deck, o foco é gerenciado para widgets interativos. O comportamento esperado é que o atalho `Esc` libere o foco do widget e retorne à navegação normal. No entanto, quando o foco entra no widget através de `Tab`, `clique`, `autofocus` ou `input` de montagem, o `Esc` não age conforme esperado.

## Detalhes
- **Problema**: O `Esc` que só age com `focus='widget'` falha quando o foco DOM entra por `Tab`, `clique`, `autofocus` ou `input` de mount.
- **Solução Proposta**: Derive o foco de `focusin/focusout` e libere no `Esc` qualquer `activeElement` dentro de `[data-widget]`. Registre o `keydown` em captura no `window` antes dos widgets para garantir que o `Esc` sempre tenha prioridade.

## Próximos Passos
1. Implementar a detecção de `focusin/focusout` para widgets.
2. Registrar o `keydown` em captura no `window`.
3. Testar a solução em diferentes cenários de foco (Tab, clique, autofocus, input de mount).
4. Refinar a implementação com base nos resultados dos testes.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Chrome file: bloqueia script type=module com src"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, tmp]
candidate_id: "8491945d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Chrome file: bloqueia script type=module com src

## Contexto
Quando um HTML é aberto localmente usando o protocolo `file:`, o navegador Chrome bloqueia a execução de scripts do tipo `module` que usam o atributo `src`. Isso ocorre devido a restrições de CORS (Cross-Origin Resource Sharing).

## Detalhes
- **Problema**: Scripts do tipo `module` com `src` não são carregados no HTML aberto por `file:`.
- **Solução**: Use scripts clássicos (`<script type="text/javascript">`) com um namespace compartilhado e inclua-os em ordem. O build final pode inliner esses scripts para evitar problemas de CORS.

## Próximos passos
1. Substituir os scripts do tipo `module` por scripts clássicos.
2. Incluir os scripts em ordem, garantindo que dependências sejam carregadas antes dos scripts principais.
3. Realizar um build final para inliner os scripts, eliminando a necessidade de CORS.

## Conexões
- [[Design de Interface com Agente]]

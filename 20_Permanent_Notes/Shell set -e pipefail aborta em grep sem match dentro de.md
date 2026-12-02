---
title: "Shell: set -e + pipefail aborta em grep sem match dentro de $(...)"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "9de741c2"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Shell: set -e + pipefail aborta em grep sem match dentro de $(...)

## Contexto
Em scripts bash que utilizam `set -euo pipefail`, qualquer comando que falhe (retornando um código de status não-zero) resultará na interrupção do script. Isso inclui o uso de `grep` dentro de uma expansão de parênteses `$()`.

## Detalhes
Quando `grep` não encontra um match, ele retorna um código de status de erro (geralmente 1). Como o script tem `set -e`, qualquer comando com falha interromperá a execução. Isso pode levar a comportamentos inesperados em scripts que dependem da saída do `grep`.

Para evitar que o script aborte, é recomendável adicionar `|| true` à linha de atribuição:
```bash
x=$(grep ... | sed ...) || true
```

Em fixtures de teste, especialmente quando lidando com bytes hexadecimais, é necessário usar dois passos para formatar corretamente. Por exemplo, para imprimir um byte em formato hexadecimal:
```bash
printf \"$(printf '\\\\x%02x' n)\"
```

## Próximos passos
- Verificar todos os scripts bash que usam `set -euo pipefail` e `grep` dentro de parênteses.
- Atualizar as fixtures de teste para incluir o uso correto de `printf` com bytes hexadecimais.

## Conexões
- [[Design de Interface com Agente]]

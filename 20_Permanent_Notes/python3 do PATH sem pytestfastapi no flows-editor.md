---
title: "python3 do PATH sem pytest/fastapi no flows-editor"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "37052e2f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# python3 do PATH sem pytest/fastapi no flows-editor

## Contexto
O venv harness2 no PATH não tem pytest nem fastapi, o que dificulta a execução de testes automatizados no flows-editor.

## Detalhes
- **Venv**: harness2
- **Python Version**: /usr/bin/python3.8
- **Problema**: Ausência de pytest e fastapi no venv.
- **Solução Alternativa**: Rodar `make` com PYTHON=/usr/bin/python3.
- **Teste Alternativo**: Playwright smoke test com reuseExistingServer para validar o bundle velho, verificando a hash dos assets contra ui/dist.

## Próximos Passos
1. Verificar se a solução alternativa (make com PYTHON=/usr/bin/python3) funciona como esperado.
2. Implementar o teste alternativo usando Playwright.
3. Documentar os passos para replicar o ambiente de teste.

## Conexões
- [[Design de Interface com Agente]]

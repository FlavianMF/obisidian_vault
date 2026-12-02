---
title: "Campo novo no estado do motor não chega à API: RunView monta o JSON campo a campo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "e15b17b7"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Campo novo no estado do motor não chega à API: RunView monta o JSON campo a campo

## Contexto
No flows-editor, o módulo `server/app.py` contém a função `RunView.build`, que projeta cada campo do nó explicitamente. No entanto, quando um novo campo é adicionado ao estado do motor (ex.: `loop_count`), ele não aparece na API até que a função `build` seja alterada, as fixtures `node_*.json` sejam atualizadas e a documentação em `docs/api.md` seja revisada.

## Detalhes
- **Projeto**: dotfiles
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: ["92c560a1-6310-4539-8d34-1dd5049720a2"]

## Armadilhas
- Alterar a função `RunView.build` pode afetar o desempenho e a consistência dos dados.
- As fixtures `node_*.json` precisam ser atualizadas para refletir o novo campo.
- A documentação em `docs/api.md` deve ser revisada para incluir informações sobre o novo campo.

## Próximos passos
1. Revisar e atualizar a função `RunView.build` para incluir o novo campo.
2. Atualizar as fixtures `node_*.json` para refletir o novo campo.
3. Revisar e atualizar a documentação em `docs/api.md` para incluir informações sobre o novo campo.
4. Testar a API para garantir que o novo campo está sendo corretamente projetado e exibido.

## Conexões
- [[Design de Interface com Agente]]

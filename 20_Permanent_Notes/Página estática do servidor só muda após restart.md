---
title: "Página estática do servidor só muda após restart"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "7dac87be"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Página estática do servidor só muda após restart

## Contexto
O flows-editor lê o arquivo `server/static/index.html` durante a inicialização da aplicação (em `create_app`, especificamente em `PAGE.read_text`). No entanto, alterações feitas no arquivo HTML não são refletidas no servidor já em execução.

## Detalhes
- **Projeto**: dotfiles
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **IDs de sessão**: 95a2abb4-0a7a-4125-a250-9d24ea788125

## Próximos passos
Reinicie o servidor com `make flow-serve` para que as alterações no arquivo `index.html` sejam refletidas.

## Conexões
- [[Design de Interface com Agente]]

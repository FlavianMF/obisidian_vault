---
title: "Patch sem reload via fragmento renderizado no servidor, não via JSON"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-obisidian-vault-visual]
candidate_id: "e1256c48"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Patch sem reload via fragmento renderizado no servidor, não via JSON

## Contexto
O objetivo é implementar um patch que permita atualizar partes do interface do usuário (UI) sem necessidade de recarregar a página inteira. Isso é particularmente útil em aplicativos web onde a interatividade é crucial.

## Detalhes
1. **Parcial Jinja**: Identificar e localizar o fragmento Jinja que será atualizado.
2. **Troca de Corpo Inteiro**: Substituir o corpo inteiro do fragmento Jinja com o novo conteúdo.
3. **Escape e Allowlist**: Gerenciar escape e allowlist no servidor para evitar ataques XSS.
4. **Pulo do Poll**: Ignorar o poll durante ações em voo.
5. **Reaplicação de Filtro**: Após a troca, reaplicar qualquer filtro necessário.
6. **Restauração de Foco**: Restaurar o foco em elementos com IDs estáveis, não baseado no texto do comando.

## Próximos Passos
- Implementar a lógica para identificar e localizar o fragmento Jinja.
- Desenvolver a função para substituir o corpo inteiro do fragmento Jinja.
- Adicionar mecanismos de escape e allowlist no servidor.
- Implementar a lógica para pular o poll durante ações em voo.
- Reaplicar filtros após a troca.
- Restaurar foco em elementos com IDs estáveis.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

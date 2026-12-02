---
title: "status.txt do Traycer só atualiza no épico ativo"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, dotfiles]
candidate_id: "da92ff32"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# status.txt do Traycer só atualiza no épico ativo

## Contexto
O problema descreve uma situação onde artifacts gravados em disco em um épico específico (ex.: e1da89de) não são refletidos no arquivo `status.txt` desse épico. O arquivo `status.txt` fica obsoleto, e o spike de kind/story só valida corretamente no épico da sessão atual.

## Detalhes
- **Projeto**: dotfiles
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **IDs de Sessão**: 89fd747b-16fe-4394-88c5-326897f804a2

## Armadilhas
- Verificar o arquivo `status.txt` apenas no épico da sessão atual.
- O spike de kind/story só valida corretamente no épico da sessão atual.

## Próximos passos
- Investigar a causa do problema no arquivo `status.txt`.
- Implementar uma solução para garantir que artifacts em qualquer épico sejam refletidos corretamente no `status.txt`.
- Testar a solução em diferentes cenários para garantir que o problema não persista.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

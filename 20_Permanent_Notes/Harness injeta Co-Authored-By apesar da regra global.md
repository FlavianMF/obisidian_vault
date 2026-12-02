---
title: "Harness injeta Co-Authored-By apesar da regra global"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "90376091"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Harness injeta Co-Authored-By apesar da regra global

## Contexto
O harness do Claude Code adiciona automaticamente um rodapé `Co-Authored-By` em commits, o que contradiz a regra definida no arquivo `AGENTS.md`.

## Detalhes
- **Regra Global**: O `AGENTS.md` especifica que commits devem seguir uma certa estrutura, sem incluir o `Co-Authored-By`.
- **Problema**: O harness do Claude Code está ignorando essa regra e adicionando automaticamente o `Co-Authored-By`.
- **Consequências**: Isso pode levar a commits que não atendem aos padrões definidos, potencialmente causando problemas de integração ou revisão.

## Armadilhas
- **Comitado Incorretamente**: Se o commit for feito sem seguir a regra, pode ser necessário corrigir o commit usando `git commit --amend`.
- **Perda de Tempo**: Ocorrerá um atraso extra para ajustar o commit conforme as regras definidas.

## Próximos passos
1. **Verificar Configuração do Harness**: Confirme se a configuração do harness do Claude Code pode ser ajustada para seguir a regra definida em `AGENTS.md`.
2. **Ajustar Commit**: Se necessário, use `git commit --amend` para corrigir o commit.
3. **Documentação**: Atualize a documentação ou as instruções de contribuição para refletir a nova regra e evitar futuros problemas.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

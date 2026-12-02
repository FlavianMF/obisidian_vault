---
title: "LLM local como função de uma etapa, não como agente"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-dotfiles-control-pc]
candidate_id: "bdaf8720"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# LLM local como função de uma etapa, não como agente

## Contexto
O candidato sugere uma abordagem para usar um modelo linguístico (LLM) local como parte de um processo, em vez de como um agente autônomo. A ideia é integrar o LLM em um fluxo de trabalho existente, onde ele pode ser chamado para processar tarefas específicas sem a necessidade de ferramentas adicionais ou histórico.

## Detalhes
- **Harness agêntico (OpenCode + MCPs)**: A sugestão envolve o uso de um harness agêntico que combina OpenCode e MCPs (Modelos de Conhecimento Pré-estruturados). Este harness é responsável por injetar um volume significativo de tokens (aproximadamente 200k) e lidar com a estourada janela de 32k.
- **Chamada local**: O LLM é chamado diretamente, sem a necessidade de ferramentas adicionais ou histórico. Isso envolve fornecer apenas um arquivo, uma instrução e um schema como entrada.
- **Saída em diff**: A saída do LLM é gerada no formato diff, permitindo uma comparação visual entre o estado atual e o estado desejado.
- **Validador determinístico**: Um validador determinístico garante que a saída do LLM seja sempre a mesma para as mesmas entradas, proporcionando consistência e confiabilidade.
- **Orquestrador em nuvem**: O orquestrador em nuvem é responsável por revisar e commitar a saída do LLM, garantindo que o processo seja automatizado e eficiente.

## Próximos passos
1. **Implementação inicial**: Desenvolver um protótipo básico da abordagem descrita.
2. **Testes unitários**: Criar testes unitários para validar a funcionalidade do LLM local.
3. **Integração com o fluxo de trabalho existente**: Integrear o LLM local no fluxo de trabalho do projeto `traycer-dotfiles-control-pc`.
4. **Validação e revisão**: Revisar a saída do LLM usando o validador determinístico e garantir que ela atenda aos requisitos.
5. **Commit e automação**: Automatizar o processo de commit e integração em nuvem.

Esta abordagem promete simplificar o uso do LLM local em processos existentes, proporcionando maior eficiência e controle sobre o fluxo de trabalho.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

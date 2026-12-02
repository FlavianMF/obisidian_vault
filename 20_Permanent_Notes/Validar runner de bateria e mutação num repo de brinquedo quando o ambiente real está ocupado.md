---
title: "Validar runner de bateria e mutação num repo de brinquedo quando o ambiente real está ocupado"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [autobuild, validation, parallelism, confirmation, abatement, testing]
source_inbox: "92bdfab9-validar-runner-de-bateria-e-mutacao-num-repo-de-brinquedo-qu.md"
tier: "L1"
score: 0.817
provenance: sb-nightly-triage
confidence: low
---

# Validar runner de bateria e mutação num repo de brinquedo quando o ambiente real está ocupado

Com outro agente rodando mutações no worktree real, valide a lógica do runner (paralelo, confirmação em série, abate por spec alvo, restauração após SIGTERM) num repo de brinquedo com o Playwright real e sondas falsas. Evita carga extra e falso abate no ambiente real.

# Validar runner de bateria e mutação num repo de brinquedo quando o ambiente real está ocupado

## Contexto
O objetivo é validar a lógica do runner de bateria e mutação em um ambiente simulado, garantindo que ele funcione corretamente mesmo quando o ambiente real está ocupado. Isso envolve testar paralelismo, confirmação em série, abate por spec alvo e restauração após SIGTERM.

## Detalhes
- **Ambiente Simulado**: Utilizar um repo de brinquedo para simular o ambiente real.
- **Playwright Real**: Integração com o Playwright real para testes reais.
- **Sondas Falsas**: Implementar sondas falsas para evitar carga extra no ambiente real.
- **Validações**:
  - Paralelismo: Verificar se as mutações são processadas de forma paralela.
  - Confirmação em Série: Garantir que as confirmações são realizadas em série, conforme o planejado.
  - Abate por Spec Alvo: Testar o abate específico por spec alvo.
  - Restauração Após SIGTERM: Verificar se o runner restaura corretamente após receber um SIGTERM.

## Próximos Passos
- Configurar o repo de brinquedo e integrar com o Playwright real.
- Implementar sondas falsas.
- Escrever scripts para validar as funcionalidades do runner.
- Executar testes e registrar resultados.

## Conexões
- [[Design de Interface com Agente]]

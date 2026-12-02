---
title: "Sessoes do Traycer pulam o wrapper zsh do claude"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-webnar-iot-genai-snappy-octopus-54939bc25384]
candidate_id: "c327d8ab"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Sessoes do Traycer pulam o wrapper zsh do claude

# Sessões do Traycer pulam o wrapper zsh do claude

## Contexto
O problema ocorre com o Traycer, onde as sessões abertas parecem ignorar o wrapper zsh do claude. Isso afeta a execução de scripts como `plugins-project.sh auto` e `ecc-project.sh auto`, que normalmente rodam no wrapper.

## Detalhes
- **Plugins auto**: Rodam corretamente no wrapper zsh.
- **ecc-project.sh auto**: Roda corretamente no wrapper zsh.
- **Sessões Traycer**: Ignoram o wrapper zsh, resultando em herança incorreta de figma em projetos tipo none.
- **ecc-detect.sh**: Classifica projeto ESP-IDF como none, não c.

## Armadilhas
- Verificar se a sessão Traycer está corretamente configurada para usar o wrapper zsh.
- Confirmar se há conflitos entre as configurações do Traycer e do wrapper zsh.

## Próximos passos
- Revisar a configuração da sessão Traycer para garantir que ela use o wrapper zsh.
- Testar novamente os scripts `plugins-project.sh auto` e `ecc-project.sh auto` após a revisão.
- Verificar a classificação do projeto ESP-IDF em ecc-detect.sh.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

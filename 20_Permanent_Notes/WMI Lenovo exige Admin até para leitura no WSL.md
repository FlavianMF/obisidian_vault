---
title: "WMI Lenovo exige Admin até para leitura no WSL"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, dotfiles]
candidate_id: "54648a91"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# WMI Lenovo exige Admin até para leitura no WSL

## Contexto
O problema descrito ocorre no Windows Subsystem for Linux (WSL) ao tentar acessar informações via WMI (Windows Management Instrumentation) do Lenovo. Especificamente, a chamada `Get-CimInstance` em `root\\WMI LENOVO_GAMEZONE_DATA/LENOVO_OTHER_METHOD` resulta em "Acesso negado" sem que o comando seja executado com privilégios administrativos.

## Detalhes
- **Comando**: `Get-CimInstance -Namespace root\\WMI -ClassName LENOVO_GAMEZONE_DATA/LENOVO_OTHER_METHOD`
- **Erro**: Acesso negado
- **Resolução**: Um script elevado é necessário para gravar o estado em um arquivo de cache, permitindo que o status seja acessado sem a necessidade de privilégios administrativos.

## Próximos passos
1. Validar se o script elevado está corretamente implementado.
2. Testar o script em diferentes ambientes WSL para garantir consistência.
3. Documentar o processo e considerar a inclusão do script em um repositório de dotfiles para uso em outros sistemas.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

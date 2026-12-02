---
title: "Playwright limpa test-results e reuseExistingServer reaproveita servidor antigo"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "8dac5e30"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Playwright limpa test-results e reuseExistingServer reaproveita servidor antigo

## Contexto
O problema descrito é relacionado ao uso do Playwright para execução de testes. Especificamente, a nota aborda dois aspectos principais:
1. O caminho fixo em `/tmp` para arquivos de estado, que é previsível e pode ser um ponto de ataque.
2. O uso de `reuseExistingServer`, que reutiliza um servidor antigo, mas não especifica como isso é implementado.

## Detalhes
- **Caminho fixo em `/tmp`**: O caminho fixo em `/tmp` para arquivos de estado é previsível, o que pode ser usado para ataques de symlink. Isso significa que qualquer usuário com privilégios pode criar um arquivo simbólico em `/tmp` com o mesmo nome do arquivo de estado, potencialmente comprometendo a segurança do sistema.
- **Caminho em `ui/test-results`**: O caminho em `ui/test-results` é removido a cada rodada de teste, o que pode levar a perda de dados importantes.
- **Solução sugerida**: Use `mkdtemp 0700` sob `node_modules/.cache` para criar um diretório temporário com permissões restritas. Crie um arquivo ponteiro com troca atômica, que será lido pelo teste em `beforeEach`. Isso garante que o caminho do arquivo de estado seja único e não previsível.

## Próximos passos
- Implementar a solução sugerida usando `mkdtemp 0700` e um arquivo ponteiro com troca atômica.
- Testar a implementação para garantir que ela funcione corretamente e não cause problemas adicionais.
- Documentar a solução e atualizar o código-fonte para refletir as mudanças.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]

---
title: "git-cliff --bumped-version pre-1.0 sobe minor com feat, contra o comentario do cliff.toml"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "3695691a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git-cliff --bumped-version pre-1.0 sobe minor com feat, contra o comentario do cliff.toml

## Contexto
No projeto `traycer-cosmic-wombat-0e033100fc43`, ocorreu um problema onde o deploy-prod calculou uma versão `v0.1.0` (em vez de `v0.0.2`) com um `feat` desde a versão `v0.0.1`. O comentário no arquivo `cliff.toml` indicava que `feat` e `fix` devem aumentar o patch.

## Detalhes
- **Projeto**: traycer-cosmic-wombat-0e033100fc43
- **Fonte**: agent
- **Versão calculada pelo deploy-prod**: v0.1.0
- **Versão esperada com base no `cliff.toml`**: v0.0.2
- **Tipo de alteração**: feat
- **Arquivo de configuração**: cliff.toml

## Armadilhas
- O deploy-prod não está respeitando a política definida no `cliff.toml`.
- A PR associada não define explicitamente a versão a ser promovida.

## Próximos passos
- Verificar a configuração do `cliff.toml` para garantir que as regras de versão estejam corretas.
- Executar o comando `git cliff --bumped-version` no SHA correspondente para calcular a versão correta.
- Revisar a PR para garantir que a versão seja definida explicitamente.

## Conexões
- [[Design de Interface com Agente]]

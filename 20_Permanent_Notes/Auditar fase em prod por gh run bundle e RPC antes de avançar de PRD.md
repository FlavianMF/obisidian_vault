---
title: "Auditar fase em prod por gh run, bundle e RPC antes de avançar de PRD"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "11b355c7"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Auditar fase em prod por gh run, bundle e RPC antes de avançar de PRD

# Contexto
Este padrão descreve um checklist para auditar a fase de produção antes de avançar com uma Pull Request (PR) para a fase de Produção (PRD). A auditoria é crucial para garantir que a fase de produção esteja segura e estável.

# Detalhes
O checklist inclui os seguintes passos:

1. **Verificar Jobs de Deploy no GitHub Actions**:
   - Usar o comando `gh run view --json jobs` para visualizar os jobs de deploy.
   - Verificar se os steps de deploy estão configurados corretamente, especialmente a configuração do Auth e as migrations verdes, que indicam que os segredos estão corretamente configurados.

2. **Verificar Bundle por Marcadores de Feature**:
   - Usar o comando `curl` para verificar o bundle e garantir que ele esteja correto.
   - Verificar se há marcadores de feature no bundle.

3. **Ler o Corpo da RPC**:
   - Usar o comando `get_my_status` para ler o corpo da RPC.
   - Comparar o resultado com o estado em `origin/master`, pois o worktree pode estar atrás.

# Próximos Passos
- Implementar um script automatizado para realizar a auditoria.
- Documentar o processo de auditoria para futuras referências.
- Treinar a equipe em como realizar a auditoria manualmente.

## Conexões
- [[Design de Interface com Agente]]

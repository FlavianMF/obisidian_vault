---
title: "Autobuild em três níveis: Flash, Sonnet com revisor e loop Generator/Evaluator"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-obisidian-vault-visual]
candidate_id: "079f1a5e"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Autobuild em três níveis: Flash, Sonnet com revisor e loop Generator/Evaluator

## Contexto
O padrão descreve um processo de autobuild em três níveis, adaptado para diferentes tamanhos e tipos de projetos. Cada nível tem requisitos específicos em termos de tamanho, complexidade e segurança.

## Detalhes
1. **Flash**: 
   - Nível mais simples.
   - Limite de 2 arquivos e 50 linhas.
   - Sem temas sensíveis.
   - Ideal para projetos pequenos ou protótipos.

2. **Sonnet**:
   - Nível intermediário.
   - Requer gerente e revisor.
   - Suporta fatias maiores de código.
   - Adequado para projetos com mais complexidade e volume.

3. **Loop**:
   - Nível mais avançado.
   - Inclui contrato e rubrica.
   - Aplica-se a auth, LGPD, migrations e deploy.
   - Ideal para projetos com grandes volumes de dados e requisitos rigorosos.

## Próximos passos
- Implementar o playbook no épico 88b50838.
- Criar scripts para automatizar o processo de autobuild em cada nível.
- Realizar testes em diferentes cenários para garantir a consistência e segurança do processo.

## Conexões
- [[Design de Interface com Agente]]

---
title: "BenchPrompts do Harness² recusa 'rubrica' em pt-BR"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [benchprompts, harness2, rubrica, valorerror]
source_inbox: "501bdd6a-benchprompts-do-harness2-recusa-rubrica-em-pt-br.md"
tier: "L3"
score: 0.637
provenance: sb-nightly-triage
confidence: low
---

# BenchPrompts do Harness² recusa 'rubrica' em pt-BR

BenchPrompts.__post_init__ recusa as substrings benchmark/evaluation/grader/rubric/score nos campos work, inv_levers, dom_levers e outros. 'rubrica' contém 'rubric' e levanta ValueError. O task.md (adapter.task_prompt) não passa por esse filtro.

# BenchPrompts do Harness² recusa 'rubrica' em pt-BR

## Contexto
O problema ocorre no módulo BenchPrompts do Harness², onde a função `__post_init__` rejeita as substrings "benchmark", "evaluation", "grader", "rubric" e "score" nos campos `work`, `inv_levers`, `dom_levers` e outros. Especificamente, a palavra "rubrica" é considerada inválida porque contém "rubric" e levanta um `ValueError`.

## Detalhes
- **Módulo**: BenchPrompts
- **Função**: `__post_init__`
- **Substrings rejeitadas**: benchmark, evaluation, grader, rubric, score
- **Campo afetado**: work, inv_levers, dom_levers
- **Origem**: task.md (adapter.task_prompt)

## Armadilhas
- O filtro de substrings é aplicado a todos os campos mencionados, o que pode limitar a flexibilidade na definição de tarefas.
- A palavra "rubrica" foi mal interpretada como inválida, o que pode levar a erros inesperados.

## Próximos passos
- Verificar se há uma forma de desabilitar ou ajustar o filtro para aceitar substrings específicas.
- Documentar o problema e as armadilhas associadas para futuras referências.
- Explorar possíveis soluções alternativas para a definição de tarefas que não envolvam essas substrings.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Escrita atômica com releitura: compare valor, não bytes, e refaça a troca uma vez"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "38662d0f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Escrita atômica com releitura: compare valor, não bytes, e refaça a troca uma vez

## Contexto
Ao trocar uma linha de front matter que o host regrava (reordena chaves), comparar bytes antes do `os.replace` gera Diverged falso com `current==expected`. Releia, refaça a troca uma vez sobre os bytes novos e só então levante Diverged; converta NotACard/UnicodeDecodeError da releitura em Diverged.

## Detalhes
- **Problema**: Comparar bytes antes de `os.replace` gera Diverged falso.
- **Solução**: Releia, refaça a troca uma vez sobre os bytes novos e levante Diverged.
- **Conversão de Erro**: Converta NotACard/UnicodeDecodeError da releitura em Diverged.

## Próximos passos
- Implementar a lógica para releitura e refazendo a troca.
- Testar a solução em diferentes cenários.
- Documentar o processo e a solução.

## Conexões
- [[Design de Interface com Agente]]

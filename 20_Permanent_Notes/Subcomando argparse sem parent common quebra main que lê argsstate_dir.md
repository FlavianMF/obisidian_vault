---
title: "Subcomando argparse sem parent common quebra main() que lê args.state_dir"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "8e425aa5"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Subcomando argparse sem parent common quebra main() que lê args.state_dir

## Contexto
No projeto `flows-editor`, a função `main()` em `engine/cli.py` dependia de `args.state_dir` para funcionar corretamente. No entanto, ao adicionar um novo subcomando sem especificar `parents=[common]`, ocorreu um `AttributeError`.

## Detalhes
- **Arquivo**: `engine/cli.py`
- **Função**: `main()`
- **Problema**: Subcomando novo sem `parents=[common]` levanta `AttributeError`.
- **Solução**: Use `getattr(args, 'state_dir', None)` para evitar o erro.

## Próximos passos
- Atualizar todos os subcomandos para incluir `parents=[common]`.
- Adicionar um teste unitário para garantir que `main()` funcione corretamente com subcomandos.

## Conexões
- [[Design de Interface com Agente]]

---
title: "Seek só no slide ativo quebra a equivalência goto x navegação"
type: trap
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, trap, -deck-engine-autobuild]
source_inbox: "4690690d-seek-so-no-slide-ativo-quebra-a-equivalencia-goto-x-navegaca.md"
tier: "L3"
score: 0.847
provenance: sb-nightly-triage
confidence: low
---

# Seek só no slide ativo quebra a equivalência goto x navegação

Se o adaptador de timeline ou o setStep roda só no slide ativo, o DOM dos slides inativos guarda o estado do último caminho. Um goto numa página nova diverge. Aplique o estado de repouso a todo slide em todo apply: o passo atual no ativo e o passo 0 nos inativos.

---
title: Seek só no slide ativo quebra a equivalência goto x navegação
type: trap
tags: [deck-engine-autobuild, timeline, state-management]
created: 2026-11-09
summary: Se o adaptador de timeline ou o setStep roda só no slide ativo, o DOM dos slides inativos guarda o estado do último caminho. Um goto numa página nova diverge. Aplique o estado de repouso a todo slide em todo apply: o passo atual no ativo e o passo 0 nos inativos.
confidence: low

## Contexto
O adaptador de timeline ou o setStep atualmente operam apenas no slide ativo, o que significa que o DOM dos slides inativos mantém o estado do último caminho. Isso pode levar a problemas quando se usa um comando "goto" para navegar para uma página nova, pois o estado do slide inativo diverge.

## Detalhes
Quando se usa um comando "goto" para navegar para uma página nova, o DOM dos slides inativos mantém o estado do último caminho. Isso pode levar a problemas quando se usa um comando "goto" para navegar para uma página nova, pois o estado do slide inativo diverge.

## Próximos passos
- Implementar uma função que aplique o estado de repouso a todos os slides em cada aplicação.
- Testar a função para garantir que ela funcione corretamente em diferentes cenários.
- Documentar a mudança e atualizar qualquer outra parte do código que possa ser afetada.

## Conexões
- [[Design de Interface com Agente]]

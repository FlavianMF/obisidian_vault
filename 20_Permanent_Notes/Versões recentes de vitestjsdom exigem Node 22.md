---
title: "Versões recentes de vitest/jsdom exigem Node 22"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "9b359274"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Versões recentes de vitest/jsdom exigem Node 22

## Contexto
As versões mais recentes do pacote `vitest` (5) e `jsdom` (31) exigem que o Node.js seja a versão 22 ou superior. Isso pode causar problemas de compatibilidade para projetos que ainda estão usando versões mais antigas do Node.js.

## Detalhes
- **vitest 5**: Requer Node.js >=22.
- **jsdom 31**: Requer Node.js >=22.
- **vitest 4.1.x**: Compatível com Node.js 20.20 e superior, mas não aceita versões anteriores a 20.19.
- **jsdom 28.x**: Compatível com Node.js 20.20 e superior, mas não aceita versões anteriores a 20.19.

## Próximos passos
1. Verifique a versão do Node.js atualmente instalada no seu projeto usando o comando `node -v`.
2. Se a versão for inferior a 22, considere atualizar o Node.js.
3. Use o comando `npm view <package-name> engines.node` para verificar as versões compatíveis de cada pacote.
4. Atualize as dependências no seu `package.json` conforme necessário e execute `npm install` para instalar as versões corretas dos pacotes.

## Conexões
- [[Design de Interface com Agente]]

---
title: "icacls com nomes de grupo quebra em Windows pt-BR"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "7db91c34"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# icacls com nomes de grupo quebra em Windows pt-BR

## Contexto
No Windows em português (pt-BR), os nomes dos grupos padrão como "Administradores" e "Usuários" não funcionam corretamente com o comando `icacls`. Isso pode levar a permissões incorretas ou falhas ao tentar configurar controles de acesso.

## Detalhes
Para evitar problemas, é recomendável usar os SIDs (Security Identifiers) correspondentes:
- Administrators: *S-1-5-32-544
- Users: *S-1-5-32-545
- System: *S-1-5-18

Além disso, é importante verificar o código de saída (`LASTEXITCODE`) para confirmar se as permissões foram configuradas corretamente. Usar `Out-Null` pode esconder a falha, o que não é recomendado para diagnóstico.

## Próximos passos
1. Verificar os SIDs corretos para os grupos desejados.
2. Executar o comando `icacls` com os SIDs.
3. Verificar o `LASTEXITCODE` para confirmar a configuração das permissões.
4. Evitar usar `Out-Null` para diagnóstico.

## Conexões
- [[Design de Interface com Agente]]

---
title: Escrita privilegiada com JWT do chamador para manter ator na auditoria
type: pattern
tags: [edge-functions, jwt, audit-log, service-role]
created: 2026-11-09
summary: Em Edge Function, use service role só para o que exige (ex.: inviteUserByEmail); grave na tabela auditada com o client do JWT do chamador, senão auth.uid() fica nulo no audit_log.
confidence: low
provenance: sb-nightly-triage
---

# Escrita privilegiada com JWT do chamador para manter ator na auditoria

## Contexto
Em ambientes de Edge Function, é crucial garantir que as operações sejam realizadas apenas com os privilégios necessários. Isso ajuda a manter a segurança e a integridade dos dados.

## Detalhes
Para implementar essa prática, siga os seguintes passos:

1. **Use service role**: Configure um service role que tenha permissões limitadas para operações específicas, como `inviteUserByEmail`.
2. **Grave no audit log**: Ao realizar a operação, grave o evento na tabela auditada. Utilize o client do JWT do chamador para identificar o ator da operação. Se não for possível obter o client do JWT, o `auth.uid()` pode retornar `null`, comprometendo a integridade do log de auditoria.

## Próximos passos
- Implementar a lógica para gravar eventos no audit log.
- Testar a implementação em diferentes cenários para garantir que as permissões sejam aplicadas corretamente.
- Monitorar o log de auditoria para verificar a consistência dos dados.

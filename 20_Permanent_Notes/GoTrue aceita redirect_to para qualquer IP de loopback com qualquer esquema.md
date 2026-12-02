---
title: "GoTrue aceita redirect_to para qualquer IP de loopback com qualquer esquema"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "a8800f96"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# GoTrue aceita redirect_to para qualquer IP de loopback com qualquer esquema

## Contexto
No GoTrue v2.197, a função `redirect_to` aceita IPs de loopback (127.0.0.0/8, [::1], [::ffff:127.0.0.1]) com qualquer esquema, incluindo HTTPS, FTP e esquemas personalizados como `myapp://`. Não há configuração para desligar esse comportamento.

## Detalhes
- **Versão**: GoTrue v2.197
- **Esquemas aceitos**: https, ftp, myapp://
- **IPs de loopback**: 127.0.0.0/8, [::1], [::ffff:127.0.0.1]
- **Impacto**: Possível abuso de autenticação, pois permite redirecionamentos inseguros.

## Próximos passos
- Verificar se essa funcionalidade é necessária e se pode ser desabilitada.
- Atualizar a documentação para alertar sobre o risco.
- Implementar uma configuração para desabilitar o comportamento não seguro.

## Conexões
- [[Design de Interface com Agente]]

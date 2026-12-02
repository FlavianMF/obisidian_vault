---
title: "GoTrue aceita redirect para IP de loopback literal com qualquer esquema"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "fd460f7b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# GoTrue aceita redirect para IP de loopback literal com qualquer esquema

## Contexto
GoTrue é uma biblioteca utilizada para autenticação em aplicações web. A versão 2.197.0 apresenta um comportamento inesperado relacionado a redirects.

## Detalhes
- **Versão**: GoTrue v2.197.0
- **Problema**: Redirects para IPs de loopback literal (127.x.x.x, [::1], [::ffff:127.0.0.1]) são aceitos com qualquer esquema (https, ftp, myapp).
- **Host do site_url**: O host do site_url aceita redirects em qualquer porta, apenas com o esquema dele.
- **Configuração**: Não há desligamento por configuração.

## Armadilhas
- **Teste Location pela autoridade exata**: Verifique o Location pela autoridade exata (esquema, host e porta, depois / ? # ou fim, sem userinfo). Um userinfo com o host esperado engana o prefixo.

## Próximos passos
- Verificar se esta é uma vulnerabilidade segura.
- Documentar o comportamento para futuras referências.
- Considerar atualizações ou patches da biblioteca GoTrue.

## Conexões
- [[Design de Interface com Agente]]

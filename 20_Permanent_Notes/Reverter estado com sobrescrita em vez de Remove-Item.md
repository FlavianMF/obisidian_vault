---
title: "Reverter estado com sobrescrita em vez de Remove-Item"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flv]
candidate_id: "a6fdf3d6"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Reverter estado com sobrescrita em vez de Remove-Item

## Contexto
No projeto `flv`, enfrentamos um problema onde o usuário só tem permissões de leitura e execução (RX) na pasta. Quando tentamos remover um arquivo usando `Remove-Item`, o comando falha, impedindo a recriação do arquivo.

## Detalhes
Para resolver este problema, podemos usar a sobrescrita `{}` ao invés de `Remove-Item`. Ao fazer isso, a ACL (Lista de Controle de Acesso) do arquivo é mantida, permitindo que o arquivo seja recriado sem problemas.

## Próximos passos
- Implementar a solução no script do projeto `flv`.
- Testar a funcionalidade em ambientes de desenvolvimento e produção.
- Documentar o processo e as mudanças feitas.

## Conexões
- [[Design de Interface com Agente]]

---
title: "SysON: editor web SysML v2 sobre Sirius Web (Eclipse)"
type: concept
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [concept, syson]
candidate_id: "0a621c08"
tier: "L2"
score: 0.7
provenance: sb-nightly-triage
confidence: low
---

# SysON: editor web SysML v2 sobre Sirius Web (Eclipse)

## Contexto
SysON é um projeto de editor web para SysML v2, baseado no framework Sirius Web da Eclipse. O objetivo é criar uma interface gráfica interativa para modelagem de sistemas utilizando a linguagem SysML.

## Detalhes
- **Backend**: Spring Boot Java 21 + Maven
- **Frontend**: React/Node 24 via turbo
- **Banco de Dados**: Postgres 15
- **Dependências**: sirius-web exige GitHub PAT read:package para acessar pacotes necessários (ids github-sirius-web/emfjson/syson, ~/.npmrc)
- **Execução Rápida**: `docker compose up` em :8080
- **Import/Export**: Importação e exportação de modelos textual .sysml (pré-requisitos de dependências)

## Próximos Passos
- Configurar o acesso ao GitHub PAT read:package
- Executar o projeto usando Docker Compose
- Testar a importação e exportação de modelos .sysml

## Conexões
- [[Design de Interface com Agente]]

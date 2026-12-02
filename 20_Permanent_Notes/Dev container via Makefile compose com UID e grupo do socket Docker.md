---
title: "Dev container via Makefile + compose com UID e grupo do socket Docker"
type: concept
created: 2026-11-24
moc: "Metodologia de Projetos"
tags: [devcontainer, makefile, docker, compose, uid, gid]
source_inbox: "8a4aa101-dev-container-via-makefile-compose-com-uid-e-grupo-do-socket.md"
tier: "L3"
score: 0.953
provenance: sb-nightly-triage
confidence: low
---

# Dev container via Makefile + compose com UID e grupo do socket Docker

O Makefile exporta PROJECT_DIR, HOST_UID, HOST_GID e DOCKER_GID (stat -c %g /var/run/docker.sock). O compose usa ${VAR:?msg} para falhar cedo sem o Makefile, passa UID/GID como build args e group_add com o GID do socket. Use HOST_UID, porque UID é readonly em bash/zsh. Ferramentas fixadas por versão e checksum; network_mode host; caches em volumes nomeados.

# Dev container via Makefile + compose com UID e grupo do socket Docker

## Contexto
O objetivo é criar um devcontainer que seja flexível e seguro, utilizando Makefile para definir variáveis de ambiente necessárias e Docker Compose para configurar o ambiente de desenvolvimento.

## Detalhes
O Makefile exporta as seguintes variáveis:
- `PROJECT_DIR`: Diretório do projeto.
- `HOST_UID`: UID do usuário host.
- `HOST_GID`: GID do usuário host.
- `DOCKER_GID`: GID do grupo Docker (obtido via `stat -c %g /var/run/docker.sock`).

O Docker Compose usa `${VAR:?msg}` para garantir que todas as variáveis necessárias sejam definidas, falhando cedo caso contrário. As variáveis UID e GID são passadas como build args ao container e adicionadas ao grupo do socket Docker usando `group_add`.

É importante usar `HOST_UID` porque a variável `UID` é readonly em bash/zsh.

As ferramentas são fixadas por versão e checksum para garantir consistência entre ambientes. O modo de rede é configurado como `host` para melhor integração com o host. Volumes nomeados são usados para armazenar caches, garantindo que eles persistam entre sessões.

## Próximos passos
- Validar a implementação em um ambiente de desenvolvimento.
- Testar a criação do container e a execução dos serviços.
- Documentar os passos para configurar o ambiente de desenvolvimento.

## Conexões
- [[Metodologia de Projetos]]

---
title: Monorepo Flutter com Dart pub workspaces
type: pattern
tags: [flutter, dart, monorepo, pub, workspaces]
created: 2026-11-09
summary: Raiz com workspace e environment.flutter em versão exata; membros com resolution: workspace e dependência interna 'core: any'. Apagar pubspec.lock dos membros; lock e .dart_tool ficam só na raiz. flutter analyze na raiz cobre todos os membros, flutter test não: rodar por pacote.
confidence: low
provenance: sb-nightly-triage
---

# Monorepo Flutter com Dart pub workspaces

## Contexto
O padrão descreve uma estrutura de monorepo para projetos Flutter utilizando Dart e pub workspaces. Este modelo permite a organização de múltiplos pacotes dentro de um único repositório, facilitando o compartilhamento de código e a manutenção coletiva.

## Detalhes
- **Workspace**: A raiz do monorepo contém um workspace que define as configurações globais para todos os pacotes.
- **Environment Flutter**: O arquivo `environment.flutter` na raiz especifica a versão exata do Flutter a ser usada, facilitando a reproducibilidade e a integração contínua.
- **Membros do Workspace**: Cada pacote dentro do monorepo é um membro do workspace. Os membros podem ter dependências internas, como `core: any`, que são resolvidas pelo workspace.
- **pubspec.lock**: É recomendável apagar o arquivo `pubspec.lock` dos membros do workspace para evitar conflitos e manter a consistência entre os pacotes.
- **.dart_tool**: O diretório `.dart_tool` deve ficar na raiz do monorepo para evitar duplicação e facilitar a compilação e a execução de ferramentas.
- **flutter analyze**: A análise de código deve ser executada na raiz do monorepo para cobrir todos os pacotes.
- **flutter test**: Os testes devem ser executados por pacote, permitindo a localização rápida de problemas específicos.

## Próximos passos
- Implementar a estrutura de monorepo no projeto `flv`.
- Atualizar o pipeline CI/CD para suportar a nova estrutura.
- Realizar uma análise inicial dos pacotes para identificar dependências e problemas.

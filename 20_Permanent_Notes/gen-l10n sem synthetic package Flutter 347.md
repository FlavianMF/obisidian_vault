---
title: "gen-l10n sem synthetic package (Flutter 3.47)"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, localization, deprecation]
source_inbox: "d3f67f40-gen-l10n-sem-synthetic-package-flutter-3-47.md"
tier: "L2"
score: 0.833
provenance: sb-nightly-triage
confidence: low
---

# gen-l10n sem synthetic package (Flutter 3.47)

No Flutter 3.47 --synthetic-package está deprecado e não liga; gerados vão para arb-dir (lib/l10n). Em pub workspace, flutter pub get na raiz gera os arquivos do membro com generate: true + l10n.yaml no app.

# gen-l10n sem synthetic package (Flutter 3.47)

## Contexto
No Flutter 3.47, a opção `--synthetic-package` foi deprecada e não tem mais efeito. Os arquivos gerados agora estão localizados no diretório `arb-dir` (geralmente `lib/l10n`).

## Detalhes
Em um workspace do pub, ao executar `flutter pub get` na raiz do projeto, os arquivos de localização gerados para membros com `generate: true` e configurados em `l10n.yaml` no app serão criados.

## Próximos passos
- Verificar a configuração de `l10n.yaml` no app.
- Executar `flutter pub get` na raiz do projeto para gerar os arquivos de localização.
- Atualizar scripts ou pipelines que dependam da opção `--synthetic-package`.

## Conexões
- [[Design de Interface com Agente]]

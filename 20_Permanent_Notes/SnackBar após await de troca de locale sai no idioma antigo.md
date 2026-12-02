---
title: "SnackBar após await de troca de locale sai no idioma antigo"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, localization, state_management]
source_inbox: "f63f00e8-snackbar-apos-await-de-troca-de-locale-sai-no-idioma-antigo.md"
tier: "L3"
score: 0.703
provenance: sb-nightly-triage
confidence: low
---

# SnackBar após await de troca de locale sai no idioma antigo

Em widget com ListenableBuilder, notifyListeners() altera o locale mas o rebuild só ocorre no próximo frame; o código depois do await ainda lê AppLocalizations.of(context) no idioma antigo. Teste deve esperar o texto do idioma anterior; o comportamento depende do instante do rebuild.

# SnackBar após await de troca de locale sai no idioma antigo

## Contexto
No projeto `outlet_promo`, há um widget que utiliza `ListenableBuilder` para monitorar mudanças no `locale`. Quando o `locale` é alterado, `notifyListeners()` é chamado para notificar os ouvintes. No entanto, o rebuild do widget só ocorre no próximo frame, o que pode levar a problemas se o código após o `await` tentar acessar `AppLocalizations.of(context)` no idioma antigo.

## Detalhes
- **Widget**: Utiliza `ListenableBuilder` para monitorar mudanças no `locale`.
- **Problema**: Após chamar `notifyListeners()`, o rebuild do widget ocorre no próximo frame, resultando em um `SnackBar` exibido no idioma antigo.
- **Causa**: O código após o `await` ainda lê `AppLocalizations.of(context)` no idioma antigo.
- **Teste**: O teste deve esperar o texto do idioma anterior para garantir que o `SnackBar` seja exibido corretamente.

## Próximos passos
1. **Investigar**: Verificar se há uma maneira de forçar um rebuild imediato após a chamada de `notifyListeners()`.
2. **Testes adicionais**: Adicionar testes que verifiquem o comportamento do widget em diferentes instantes do rebuild.
3. **Documentação**: Atualizar a documentação do widget para alertar sobre este comportamento potencial.

## Conexões
- [[Design de Interface com Agente]]

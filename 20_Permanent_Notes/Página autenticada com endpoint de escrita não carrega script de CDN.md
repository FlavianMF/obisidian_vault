---
title: "Página autenticada com endpoint de escrita não carrega script de CDN"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, traycer-obisidian-vault-visual]
candidate_id: "78c76a2a"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Página autenticada com endpoint de escrita não carrega script de CDN

## Contexto
No projeto `traycer-obisidian-vault-visual`, foi identificado um problema onde a página autenticada não carrega o script de CDN. Este script de terceiros roda na mesma origem do cookie de sessão, o que pode levar a riscos de segurança, como a chamada à API de escrita (`/api/command`).

## Detalhes
- **Script de terceiros**: O script está sendo carregado via CDN, o que pode ser uma vulnerabilidade se não for confiável.
- **Risco de segurança**: O script pode acessar a API de escrita, permitindo possíveis ataques.
- **Solução sugerida**: Prefira usar CSS e JS estáticos servidos pelo próprio app. Isso garante que o conteúdo seja carregado de uma origem confiável e reduz o risco de ataques.
- **Funcionalidade offline**: A solução também permite que a aplicação funcione offline via Tailscale, garantindo consistência e acessibilidade.

## Próximos passos
1. **Revisar o script de CDN**: Verificar se o script é confiável e se não contém vulnerabilidades.
2. **Migrar para CSS e JS estáticos**: Implementar a solução sugerida, migrando os scripts para o próprio app.
3. **Testar offline via Tailscale**: Realizar testes para garantir que a aplicação funcione corretamente offline.
4. **Documentar a mudança**: Atualizar a documentação do projeto com as mudanças realizadas.

---

## Conexões
- [[Design de Interface com Agente]]

---
title: "App config editável por admin afrouxa regra de idade e limite"
type: trap
created: 2026-11-20
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, trap, outlet_promo-ev-prd2-3]
source_inbox: "c12bbfff-app-config-editavel-por-admin-afrouxa-regra-de-idade-e-limit.md"
tier: "L3"
score: 0.787
provenance: sb-nightly-triage
confidence: low
---

# App config editável por admin afrouxa regra de idade e limite

app_config deixa admin inserir linha por outlet e editar min/max, e get_config prefere o outlet. Regra de segurança (idade mínima, limite de tentativas) deve ler só a linha global com outlet_id nulo e aplicar piso duro na função.

---
title: App config editável por admin afrouxa regra de idade e limite
type: trap
tags: [app_config, admin, regras_de_segurança, outlet_promo-ev-prd2-3]
created: 2026-11-09
summary: app_config deixa admin inserir linha por outlet e editar min/max, e get_config prefere o outlet. Regra de segurança (idade mínima, limite de tentativas) deve ler só a linha global com outlet_id nulo e aplicar piso duro na função.
confidence: low

## Contexto
O sistema `app_config` permite que o administrador edite as configurações de idade mínima e limite de tentativas por outlet específico. No entanto, isso pode afrouxar a regra de segurança, permitindo que o admin insira linhas personalizadas para cada outlet.

## Detalhes
- **app_config**: Permite ao admin inserir linhas por outlet específico e editar valores de min/max.
- **get_config**: Prefere retornar a configuração do outlet específico, ignorando a linha global.
- **Regra de segurança**: A regra de segurança (idade mínima, limite de tentativas) deve ler apenas a linha global com `outlet_id` nulo e aplicar um piso duro na função.

## Próximos passos
1. Implementar uma verificação adicional em `get_config` para garantir que a linha global seja lida quando `outlet_id` é nulo.
2. Aplicar um piso duro na função de regras de segurança para evitar que o admin afrente as regras.
3. Realizar testes rigorosos para validar a implementação e garantir que a regra de segurança não seja afrouxada.

## Conexões
- [[Design de Interface com Agente]]

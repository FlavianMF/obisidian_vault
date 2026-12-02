---
title: "Prévia de direções visuais gerada por script com contraste calculado"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "91cd9b94"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Prévia de direções visuais gerada por script com contraste calculado

## Contexto
A tarefa envolve a geração de uma página HTML que compara diferentes direções visuais, utilizando um script Python. O objetivo é garantir que os papéis M3 reais sejam visualizados corretamente através da função `ColorScheme.fromSeed` em um ambiente de teste temporário no container. Além disso, é necessário ajustar os tons extras em OKLCH até que eles passem na avaliação WCAG.

## Detalhes
- **Papel M3 Reais**: Utilizar a função `ColorScheme.fromSeed` para gerar papéis M3 reais.
- **Container de Teste Temporário**: Realizar o teste em um ambiente de container temporário.
- **Ajuste de Tons OKLCH**: Ajustar os tons extras em OKLCH até que eles passem na avaliação WCAG.
- **Tabela de Pares Aprovados**: Criar uma tabela com pares de direções visuais aprovados.
- **Repositório**: Só o HTML gerado pelo script será enviado ao repositório.

## Próximos Passos
1. Implementar o script Python para gerar os papéis M3 reais.
2. Configurar o ambiente de teste temporário no container.
3. Ajustar os tons extras em OKLCH até que eles passem na avaliação WCAG.
4. Criar a tabela de pares aprovados.
5. Gerar a página HTML e enviar para o repositório.

## Conexões
- [[Design de Interface com Agente]]

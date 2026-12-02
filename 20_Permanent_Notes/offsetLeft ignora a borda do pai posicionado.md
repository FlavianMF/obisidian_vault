---
title: "offsetLeft ignora a borda do pai posicionado"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [javascript, positioning, flv]
source_inbox: "f0326244-offsetleft-ignora-a-borda-do-pai-posicionado.md"
tier: "L3"
score: 0.897
provenance: sb-nightly-triage
confidence: low
---

# offsetLeft ignora a borda do pai posicionado

Ao medir posição de um elemento dentro de um container somando offsetLeft/offsetTop pela cadeia offsetParent, some também clientLeft/clientTop de cada pai intermediário; sem isso a animação de voo erra pela largura da borda (2-3 px).

# offsetLeft ignora a borda do pai posicionado

## Contexto
Quando se tenta medir a posição exata de um elemento dentro de um contêiner, utilizando `offsetLeft` e `offsetTop`, é comum somar a cadeia de `offsetParent`. No entanto, essa abordagem pode levar a erros significativos, especialmente quando os elementos têm bordas ou padding.

## Detalhes
Ao medir a posição de um elemento dentro de um container, é necessário considerar não apenas `offsetLeft` e `offsetTop`, mas também `clientLeft` e `clientTop` de cada pai intermediário. A falta de consideração desses valores pode resultar em erros na medida da posição, especialmente quando as bordas dos elementos têm largura significativa (geralmente 2-3 pixels).

## Armadilhas
- **Falta de consideração de bordas**: Ao somar apenas `offsetLeft` e `offsetTop`, a largura da borda dos elementos pai é ignorada, levando a posições incorretas.
- **Erros na animação**: Quando a posição medida é usada para animações, como o "voo" de um elemento, esses erros podem resultar em movimentos inesperados.

## Próximos passos
1. **Revisar código**: Verificar todos os lugares onde `offsetLeft` e `offsetTop` são utilizados para medir posições.
2. **Incorporar `clientLeft` e `clientTop`**: Adicionar a soma de `clientLeft` e `clientTop` em todas as medidas de posição.
3. **Testar animações**: Realizar testes rigorosos para garantir que as animações não estejam afetadas negativamente pela correção das posições.

## Conexões
- [[Design de Interface com Agente]]

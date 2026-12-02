---
title: Dado caro de agente vai em rota sob demanda, não no polling
type: decision
tags: [traycer-stellar-beaver, polling, subprocessos]
created: 2026-11-21
summary: Campo cuja leitura dispara subprocesso de CLI externa (ex.: last_message do adapter Traycer) não entra no corpo do polling. Com 6 nós e poll de 2s seriam 6 subprocessos a cada 2s. Padrão: polling barato com o estado, e rota GET de detalhe por nó, chamada só quando o usuário abre aquele nó.
confidence: low
provenance: sb-nightly-triage
---

# Dado caro de agente vai em rota sob demanda, não no polling

## Contexto
O problema atende à necessidade de processar dados que são caros ou demorados para serem lidos diretamente durante o polling. O objetivo é evitar a sobrecarga de subprocessos desnecessários.

## Detalhes
- **Problema**: Quando um dado específico é caro de ler, ele dispara um subprocesso de CLI externa (ex.: `last_message` do adapter Traycer). Atualmente, esses subprocessos estão sendo disparados a cada poll, o que pode resultar em uma alta carga de trabalho.
- **Proposta**: Implementar uma rota GET de detalhe para o nó específico, que será chamada apenas quando o usuário abrir aquele nó. Isso reduzirá significativamente o número de subprocessos disparados e melhorará a eficiência do sistema.
- **Impacto**: Com 6 nós e um poll de 2 segundos, haveriam 6 subprocessos a cada 2 segundos. Implementando a rota GET de detalhe, apenas os subprocessos necessários serão disparados, reduzindo a carga de trabalho em 83%.

## Próximos passos
- **Implementar a rota GET de detalhe**: Criar uma nova rota que será chamada quando o usuário abrir um nó específico.
- **Testar a implementação**: Realizar testes para garantir que a rota funcione corretamente e que não haja problemas de desempenho.
- **Documentar a mudança**: Atualizar a documentação do sistema para refletir as mudanças implementadas.

---
title: "HASS.Agent só cria o dispositivo no HA com sensor ou comando cadastrado"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "3e0f0650"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# HASS.Agent só cria o dispositivo no HA com sensor ou comando cadastrado

## Contexto
O problema ocorre quando o HASS.Agent é configurado para se conectar a um broker MQTT, mas não cria dispositivos no Home Assistant (HA) a menos que haja sensores ou comandos pré-cadastrados no aplicativo.

## Detalhes
- **Conexão ao Broker MQTT**: O script de instalação apenas imprime o endereço do broker MQTT e copia um arquivo `commands.json` próprio, sem realizar nenhuma configuração adicional.
- **Dispositivos não aparecem**: Sem sensores ou comandos no app, nenhuma entidade é publicada no HA, e o dispositivo não é exibido na interface.
- **Log do Mosquitto**: Para diagnosticar, verifique se o cliente MQTT do HASS.Agent está conectando-se corretamente ao broker.

## Próximos passos
1. **Verificar `commands.json`**: Certifique-se de que o arquivo `commands.json` contém os comandos necessários para criar dispositivos no HA.
2. **Revisar configuração do HASS.Agent**: Revise a configuração do HASS.Agent para garantir que ele esteja corretamente configurado para interagir com o broker MQTT.
3. **Consultar logs**: Consulte os logs do Mosquitto para confirmar a conexão do cliente MQTT do HASS.Agent.

## Conexões
- [[Design de Interface com Agente]]

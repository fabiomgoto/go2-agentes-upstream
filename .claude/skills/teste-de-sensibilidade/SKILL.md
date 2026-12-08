---
name: teste-de-sensibilidade
description: Varia cada peso da política em ±20% e verifica se o primeiro lugar do ranking muda, sinalizando empate técnico.
usada_por: [priorizacao]
codigo: upstream/priorizacao.py · sensibilidade()
---
# Teste de sensibilidade
Pergunta: **o líder continua líder se mudarmos um pouco os pesos?**
- Estável: a recomendação é robusta.
- Instável: empate técnico. O agente não escolhe; leva à pessoa responsável com as alternativas.

É a proteção contra a priorização decidida por quem "grita mais alto": a disputa passa a ser sobre os pesos, que são explícitos.
**Testes:** `test_sensibilidade_detecta_empate_tecnico`, `test_lider_claro_e_estavel`.

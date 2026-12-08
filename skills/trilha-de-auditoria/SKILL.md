---
name: trilha-de-auditoria
description: Registra cada ação de um agente (agrupar, devolver, pontuar, enquadrar) com motivo, dados usados e versão da política.
usada_por: [triagem, priorizacao, business-case]
codigo: upstream/auditoria.py · Trilha
---
# Trilha de auditoria
Cada registro tem: quando, agente, demanda, ação, motivo, dados e versão da política. Sai em `trilha.jsonl`, uma linha por ação.
Pergunta que a trilha precisa responder: **por que esta demanda está nesta posição, nesta alçada?**
**Teste:** `test_fluxo_completo_gera_relatorio_e_trilha`.

---
name: agrupar-duplicadas
description: Identifica pedidos que tratam do mesmo problema, agrupa na primeira demanda e soma evidências e objetivos.
usada_por: [triagem]
codigo: upstream/triagem.py · agrupar_duplicadas(), similaridade()
---
# Agrupar duplicadas
1. Comparar título + problema de cada pedido com as demandas já aceitas (similaridade de 0 a 1).
2. A partir de 0,55, agrupar na primeira e somar os objetivos declarados.
3. Registrar na trilha: "D02 agrupada em D01".

Limite: similaridade textual. Em produção, trocar por embeddings, mantendo os mesmos testes.
**Testes:** `test_duplicadas_sao_agrupadas`, `test_duplicada_soma_objetivos`, `test_demandas_diferentes_nao_agrupam`.

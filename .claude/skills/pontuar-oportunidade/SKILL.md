---
name: pontuar-oportunidade
description: Calcula a pontuação de 0 a 100 de cada oportunidade com os pesos da política e propõe o ranking.
usada_por: [priorizacao]
codigo: upstream/priorizacao.py · pontuar(), ranking()
---
# Pontuar oportunidade
Fórmula: **(aderência ponderada aos objetivos × valor) ÷ esforço**, normalizada de 0 a 100.
- Aderência: nenhuma 0, baixa 1, média 3, alta 5, ponderada pelos pesos da política.
- Valor e esforço em faixas (baixo 1, médio 3, alto 5). Nunca número pontual sem origem.

O ranking é uma **proposta**. Quem decide é o dono do portfólio.
**Testes:** `test_pontuacao_entre_0_e_100`, `test_menor_esforco_pontua_mais`.

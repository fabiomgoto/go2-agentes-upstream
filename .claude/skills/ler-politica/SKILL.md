---
name: ler-politica
description: Carrega a política de investimento vigente antes de qualquer análise e recusa seguir se ela estiver ausente ou inconsistente.
usada_por: [triagem, priorizacao, business-case]
codigo: upstream/politica.py · carregar()
---
# Ler a política
1. Abrir `politica/politica.yaml`.
2. Conferir que os pesos dos objetivos somam 1,0. Se não somarem, parar e avisar o dono da política.
3. Registrar a versão da política em toda saída e na trilha.

**Nunca** alterar a política. Ela é do comitê.
**Teste:** `test_politica_recusa_pesos_que_nao_somam_1`.

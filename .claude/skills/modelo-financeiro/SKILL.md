---
name: modelo-financeiro
description: Calcula VPL e payback em três cenários (conservador 60%, base 100%, otimista 130% do benefício) com a taxa e o horizonte da política.
usada_por: [business-case]
codigo: upstream/business_case.py · modelo_financeiro()
---
# Modelo financeiro
- Custo no mês 0; benefício a partir do fim da implantação.
- Taxa de desconto e horizonte vêm da política.
- O cenário conservador aparece sempre, na primeira coluna.
- Benefício sem origem vira premissa "a confirmar", com dono.

**Testes:** `test_payback_e_vpl_de_caso_conhecido`, `test_sem_beneficio_nao_tem_payback`.

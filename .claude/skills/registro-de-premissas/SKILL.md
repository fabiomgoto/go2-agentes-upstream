---
name: registro-de-premissas
description: Registra cada número do business case com origem, dono, confiança e status, e bloqueia a decisão enquanto uma premissa crítica estiver sem origem.
usada_por: [business-case]
codigo: upstream/premissas.py · registrar(), pendentes_criticas()
---
# Registro de premissas
1. Para cada premissa (custo, benefício mensal, prazo de implantação), registrar valor, origem, dono e confiança.
2. Sem origem: status **a confirmar**, confiança baixa, dono = patrocinador (ou solicitante).
3. Premissa **crítica** (definida na política) a confirmar: o business case fica **aguardando premissas** e não vai à decisão, em nenhuma alçada.
4. Premissa não crítica a confirmar: aparece no relatório, mas não bloqueia.

Por quê: o revisor deve questionar a premissa, não a planilha. Número sem origem não decide investimento.
Saída: `exemplos/saida/premissas.csv` e seção 4 do relatório.
**Testes:** `test_premissa_sem_origem_fica_a_confirmar_com_dono`, `test_premissa_critica_pendente_bloqueia_decisao`, `test_premissa_nao_critica_pendente_nao_bloqueia`, `test_todas_com_origem_fica_pronto`.

---
name: criterios-de-entrada
description: Verifica se uma demanda tem os campos mínimos da política e devolve ao solicitante exatamente o que falta.
usada_por: [triagem]
codigo: upstream/triagem.py · verificar_entrada()
---
# Critérios de entrada
1. Ler os campos obrigatórios em `entrada.campos` da política.
2. Listar os que estão vazios.
3. Se faltar algo: status **devolvida**, com a lista. Não julgar o mérito.
4. Demandas com `obrigatoria: true` seguem trilha própria, fora do ranking de retorno.

Modelo de devolutiva: "Para analisarmos {titulo}, faltam: {campos}. Assim que completar, a demanda volta para a fila."
**Testes:** `test_incompleta_e_devolvida_com_o_que_falta`, `test_obrigatoria_fica_fora_do_ranking`.

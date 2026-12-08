---
name: devolutiva
description: Escreve ao solicitante de uma demanda devolvida o que falta e como preencher cada campo, com o modelo da política.
usada_por: [triagem]
codigo: upstream/devolutiva.py · escrever()
---
# Devolutiva
1. Receber a demanda com a lista de campos faltando (saída de `criterios-de-entrada`).
2. Montar assunto e corpo com o modelo `devolutiva` da política.
3. Para cada campo, incluir a orientação de preenchimento da política.
4. Garantir que a demanda mantém a posição de chegada quando voltar completa.

A mensagem é **rascunho**: uma pessoa revisa e envia. Tom de ajuda, não de recusa.
Saída: `exemplos/saida/devolutivas.md`.
**Testes:** `test_devolutiva_diz_o_que_falta_e_como_preencher`, `test_devolutiva_sem_solicitante_nao_quebra`.

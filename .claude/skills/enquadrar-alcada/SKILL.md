---
name: enquadrar-alcada
description: Define quem decide cada business case (A, B ou C) pelo custo, pelo risco e pelo retorno, conforme as alçadas da política.
usada_por: [business-case]
codigo: upstream/business_case.py · enquadrar_alcada()
---
# Enquadrar alçada
1. Fora da política de retorno (VPL base abaixo do mínimo ou payback acima do máximo): **C**, sempre.
2. Senão, a primeira alçada cujo custo máximo e riscos permitidos atendam.
3. Em dúvida, subir de faixa.

**Testes:** `test_alcadas`, `test_fora_da_politica_vai_ao_comite`.

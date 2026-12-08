---
name: criterio-de-parada
description: Define na entrada a métrica, o prazo da primeira evidência e o que fazer se ela não vier.
usada_por: [business-case]
codigo: upstream/business_case.py · criterio_parada()
---
# Critério de parada
Toda iniciativa nasce com três respostas:
1. **Métrica:** o que prova a hipótese.
2. **Prazo:** fim da implantação + prazo da política.
3. **Se não vier:** ação definida na política (reavaliar, pivotar ou encerrar).

Decidir antes de começar evita discutir o encerramento depois do estouro.

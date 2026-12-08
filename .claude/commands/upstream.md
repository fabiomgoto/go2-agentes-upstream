---
description: Roda o fluxo completo do upstream (triagem, priorização e business case) em um arquivo de demandas ou em pedidos em texto.
argument-hint: "[arquivo .yaml ou .md]"
---
Rode o fluxo do upstream em `$ARGUMENTS` (se vazio, use `exemplos/demandas.yaml`).

1. Se o arquivo for texto livre (.md), use o subagente **triagem** para convertê-lo em YAML e validar.
2. Use o subagente **triagem** para triar.
3. Use o subagente **priorizacao** para o ranking e o teste de sensibilidade.
4. Use o subagente **business-case** para os três primeiros.
5. Gere o relatório: `python -m upstream.cli tudo <arquivo yaml> --saida exemplos/saida-agentes`.
6. Termine com um resumo executivo de até 10 linhas: o que está pronto para decisão, em qual alçada, o que está bloqueado e por quê, e as devolutivas a enviar.

Lembre: os agentes preparam; quem decide é a alçada indicada.

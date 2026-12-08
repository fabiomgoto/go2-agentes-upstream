# Changelog

## 0.3 · 07/12/2026
- Skill **devolutiva**: mensagem ao solicitante com o que falta e como preencher cada campo, a partir do modelo na política.
- Skill **registro-de-premissas**: cada número com origem, dono, confiança e status; premissa crítica sem origem bloqueia a decisão.
- Política 0.3: modelo de devolutiva e lista de premissas críticas.
- Caso fictício com patrocinadores e origens; novas saídas `devolutivas.md` e `premissas.csv`.
- 22 testes automatizados (7 novos).

## 0.2 · 07/12/2026
- Estrutura em pastas: politica, agentes, skills, upstream, tests, exemplos.
- Política em YAML, legível por máquina.
- 9 skills com código Python: ler-politica, trilha-de-auditoria, criterios-de-entrada, agrupar-duplicadas, pontuar-oportunidade, teste-de-sensibilidade, modelo-financeiro, enquadrar-alcada, criterio-de-parada.
- Caso fictício "Banco Exemplo" com 6 demandas e relatório gerado.
- 15 testes automatizados no GitHub Actions.

## 0.1 · 07/12/2026
- Versão inicial: política e três agentes em Markdown.

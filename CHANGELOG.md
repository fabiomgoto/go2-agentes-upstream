# Changelog

## 0.4.2 · 08/12/2026
- Novo nome: Agentes de decisão de portfólio (repositório go2-portfolio-decision-agents; o endereço antigo redireciona).

## 0.4.1 · 07/12/2026
- Teste real dos agentes no Claude Code com os pedidos em texto: a conversão do subagente de Triagem virou o gabarito dos testes. Mais rigoroso que o gabarito anterior: número sem fonte não conta como evidência.

## 0.4 · 07/12/2026
- **Agentes executáveis no Claude Code:** `.claude/agents/` (triagem, priorizacao, business-case), comando `/upstream` e `CLAUDE.md` com as regras gerais.
- Skills movidas para `.claude/skills/`, onde o Claude Code as reconhece.
- Linha de comando `python -m upstream.cli` (validar, triagem, priorizacao, business-case, tudo), com saída em JSON para os agentes.
- Validação de formato das demandas antes de qualquer análise.
- Pedidos em texto livre de exemplo e a conversão esperada pelo agente de Triagem.
- Demanda sem faixa de valor ou esforço fica fora do ranking ("sem estimativa"); premissa crítica ausente bloqueia a decisão.
- Botão para rodar no GitHub Codespaces, guia "Comece em 2 minutos" e licença MIT.
- 31 testes automatizados (9 novos).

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

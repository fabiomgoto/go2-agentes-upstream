# Agentes de decisão de portfólio

Projeto de referência: três agentes de IA (triagem, priorização, business case) que preparam decisões de portfólio a partir de uma política escrita pelo comitê.

## Regras para qualquer agente neste repositório
- Leia `politica/politica.yaml` antes de analisar. **Nunca altere a política.**
- **As regras estão no código** (`upstream/`). Use `python -m upstream.cli ...` para pontuar, calcular e enquadrar. Não refaça contas de cabeça.
- **Nenhum número sem origem.** Dado ausente vira pendência ou premissa a confirmar.
- **Agente prepara, pessoa decide.** Não aprove, não envie mensagens, não escolha em empate técnico.
- Toda mudança de código precisa manter `pytest -q` passando.

## Subagentes e comando
- `.claude/agents/`: triagem, priorizacao, business-case.
- `.claude/skills/`: as 11 skills, cada uma ligada a uma função testada em `upstream/`.
- `/upstream [arquivo]`: roda o fluxo completo.

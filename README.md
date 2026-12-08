# Agentes de decisão de portfólio · v0.4

*Portfolio Decision Agents*

[![testes](https://github.com/fabiomgoto/go2-portfolio-decision-agents/actions/workflows/testes.yml/badge.svg)](https://github.com/fabiomgoto/go2-portfolio-decision-agents/actions/workflows/testes.yml)
[![Abrir no Codespaces](https://img.shields.io/badge/abrir_no-Codespaces-24292f?logo=github)](https://codespaces.new/fabiomgoto/go2-portfolio-decision-agents)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)

**Da demanda à alocação de capital.** Três agentes de IA atuam no upstream e preparam a decisão de portfólio a partir de uma política escrita pelo comitê, sem tirar a decisão das pessoas.

> O agente aplica a política. O comitê decide o que exige julgamento.
> Como no crédito: o motor aplica a política; o comitê a define e julga as exceções.

**Como está montado:** o modelo de linguagem cuida do que é linguagem (ler pedidos em texto livre, redigir devolutivas e one-pagers). As regras da política ficam em código Python testado (pontuação, sensibilidade, VPL, alçada, premissas). Assim o agente não "inventa" a conta, e cada regra tem teste.

## Comece em 2 minutos

**1. Só ver o resultado:** abra o [relatório do caso fictício](exemplos/saida/relatorio.md).

**2. Rodar no navegador, sem instalar nada:** clique em **Abrir no Codespaces** (acima). O ambiente instala tudo, roda os testes e abre o relatório.

**3. Rodar na sua máquina** (Python 3.10 ou superior):

```bash
git clone https://github.com/fabiomgoto/go2-portfolio-decision-agents
cd go2-portfolio-decision-agents
pip install -r requirements.txt     # no Windows, se precisar: py -m pip install -r requirements.txt
pytest -q                           # roda os testes
python -m upstream.run              # gera exemplos/saida/relatorio.md
```

**4. Rodar os agentes de IA com o [Claude Code](https://claude.com/claude-code):** abra o Claude Code na pasta do projeto e digite:

```
/upstream exemplos/pedidos-em-texto.md
```

O agente de Triagem lê três pedidos em texto livre, converte em demandas sem inventar números, valida o formato e roda as regras. No teste real, ele devolveu os três: a cobrança cita "30% dos boletos" sem dizer a fonte, a Ouvidoria não indica objetivo, e o dashboard da diretoria descreve a solução, não o problema. A [conversão](exemplos/pedidos-em-texto.yaml) e o [relatório](exemplos/saida-agentes/relatorio.md) desse teste estão no repositório. Os agentes de Priorização e Business case seguem, e você recebe um resumo executivo. Os agentes ficam em `.claude/agents/`, as skills em `.claude/skills/`, e as regras gerais em `CLAUDE.md`. Para usar outra ferramenta (Copilot, Cursor, outro modelo), aproveite as instruções dos agentes e a linha de comando `python -m upstream.cli`.

## Veja funcionando

Seis demandas fictícias do "Banco Exemplo" passam pelo fluxo e geram este [relatório](exemplos/saida/relatorio.md):

- **Triagem:** junta dois pedidos sobre o mesmo problema, separa a demanda regulatória e devolve o pedido sem evidência com uma [mensagem pronta](exemplos/saida/devolutivas.md) dizendo o que falta.
- **Priorização:** propõe o ranking e mostra que o 1º lugar muda se os pesos variarem 20%. É um empate técnico, e o agente leva a decisão a uma pessoa em vez de escolher.
- **Business case:** VPL e payback em três cenários, a alçada de cada decisão (A, B ou C) e o [registro de premissas](exemplos/saida/premissas.csv). O crédito pré-aprovado fica **aguardando premissas**: o benefício não tem origem, então não vai a decisão nenhuma.

## Fluxo

```
Demandas ─► 1. Triagem ─► 2. Priorização ─► 3. Business case ─► Alçada A, B ou C
                 └─────────── Política de investimento ───────────┘
```

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [politica/](politica/) | Política em texto e em YAML. Escrita pelo comitê; os agentes só leem. |
| [agentes/](agentes/) | Especificação dos três agentes: missão, limites, quando chamar uma pessoa, como medir. |
| [.claude/agents/](.claude/agents/) | Os três agentes executáveis no Claude Code. |
| [.claude/skills/](.claude/skills/) | 11 skills, cada uma com instruções, código e testes. |
| [upstream/](upstream/) | Código Python das regras e a linha de comando usada pelos agentes (`python -m upstream.cli`). |
| [tests/](tests/) | 31 testes automatizados, rodados a cada mudança. |
| [exemplos/](exemplos/) | Caso fictício, pedidos em texto livre e o relatório gerado. |

## Princípios

1. **Critério antes do agente:** a política existe antes de o primeiro agente rodar.
2. **Agente prepara, pessoa decide:** nenhuma aprovação fora da alçada definida.
3. **Nenhum número sem origem:** dado ausente vira premissa a confirmar, com dono.
4. **Trilha de auditoria:** toda ação registrada com motivo e versão da política.
5. **Ciclo fechado:** o resultado medido volta para calibrar a política (próxima versão).

## Próximas versões

- 0.5: agente de Calibração, que compara o benefício realizado com o previsto.

Projeto pessoal e independente, construído do zero com dados fictícios. Não usa informações, documentos ou sistemas de nenhuma empresa em que o autor tenha trabalhado. Construído com apoio de agentes de IA (Claude), como o próprio tema propõe.

Licença MIT: use e adapte à vontade. Sugestões nas issues.

---

**Fabio Goto** · Transformação com IA · da estratégia à execução

# Agentes de IA no upstream · v0.2

[![testes](https://github.com/fabiomgoto/go2-agentes-upstream/actions/workflows/testes.yml/badge.svg)](https://github.com/fabiomgoto/go2-agentes-upstream/actions/workflows/testes.yml)

**Do discovery à decisão de investimento.** Três agentes e uma política que preparam a decisão de portfólio, sem tirar a decisão das pessoas. Cada regra é uma skill com código e teste automatizado.

> O agente aplica a política. O comitê decide o que exige julgamento.
> Como no crédito: o motor aplica a política; o comitê a define e julga as exceções.

## Veja funcionando

Seis demandas fictícias do "Banco Exemplo" passam pelo fluxo e geram este [relatório](exemplos/saida/relatorio.md):

- **Triagem:** junta dois pedidos sobre o mesmo problema, devolve um pedido sem evidência e separa a demanda regulatória.
- **Priorização:** propõe o ranking e mostra que o 1º lugar muda se os pesos variarem 20%. É um empate técnico, e o agente leva a decisão a uma pessoa em vez de escolher.
- **Business case:** VPL e payback em três cenários, e a alçada de cada decisão (A, B ou C).

## Fluxo

```
Demandas ─► 1. Triagem ─► 2. Priorização ─► 3. Business case ─► Alçada A, B ou C
                 └─────────── Política de investimento ───────────┘
```

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [politica/](politica/) | Política em texto e em YAML. Escrita pelo comitê; os agentes só leem. |
| [agentes/](agentes/) | Os três agentes: missão, limites, quando chamar uma pessoa, como medir. |
| [skills/](skills/) | 9 skills, cada uma com instruções, código e testes. |
| [upstream/](upstream/) | Código Python das skills. |
| [tests/](tests/) | 15 testes automatizados, rodados a cada mudança. |
| [exemplos/](exemplos/) | Caso fictício de ponta a ponta e o relatório gerado. |

## Rodar na sua máquina

```bash
pip install -r requirements.txt
pytest -q                       # roda os testes
python -m upstream.run          # gera exemplos/saida/relatorio.md
```

Para usar com os seus dados, edite `politica/politica.yaml` e `exemplos/demandas.yaml`.

## Princípios

1. **Critério antes do agente:** a política existe antes de o primeiro agente rodar.
2. **Agente prepara, pessoa decide:** nenhuma aprovação fora da alçada definida.
3. **Nenhum número sem origem:** dado ausente vira premissa a confirmar, com dono.
4. **Trilha de auditoria:** toda ação registrada com motivo e versão da política.
5. **Ciclo fechado:** o resultado medido volta para calibrar a política (próxima versão).

## Próximas versões

- 0.3: modelo de devolutiva e registro de premissas com dono.
- 0.4: agente de Calibração, que compara o benefício realizado com o previsto.

Dados fictícios, para demonstração. Sugestões nas issues.

---

**Fabio Goto** · Transformação com IA · da estratégia à execução

# Relatório do upstream (política 0.3-exemplo)

## 1. Triagem
- Prontas: D01, D03, D06
- Agrupadas como duplicadas: D02 → D01
- Devolvidas: D05 (falta: evidencia)
- Obrigatórias (trilha própria): D04

## 2. Priorização
| Posição | Demanda | Pontuação |
|---|---|---|
| 1 | D01 · Abertura de conta 100% pelo app | 21.7 |
| 2 | D03 · Robô para conciliação de boletos | 21.0 |
| 3 | D06 · Oferta de crédito pré-aprovado no app | 18.3 |

Teste de sensibilidade (pesos ±20%): o 1º lugar muda (OE1 -20% → D03; OE2 +20% → D03; OE3 -20% → D03). Empate técnico: levar à pessoa responsável.

## 3. Business cases
| Demanda | VPL conservador | VPL base | VPL otimista | Payback base | Alçada | Status |
|---|---|---|---|---|---|---|
| D01 | R$ 352.843 | R$ 988.072 | R$ 1.464.494 | 14 meses | B: Dono do portfólio decide | pronto para decisão |
| D03 | R$ 284.918 | R$ 534.863 | R$ 722.322 | 7 meses | A: Segue direto, com registro | pronto para decisão |
| D06 | R$ 483.924 | R$ 1.606.539 | R$ 2.448.501 | 16 meses | C: Comitê decide, com patrocinador nomeado | aguardando premissas |

## 4. Premissas
| Demanda | Premissa | Origem | Dono | Status |
|---|---|---|---|---|
| D01 | custo (crítica) | Estimativa do time de engenharia | Diretora de Varejo Digital | com origem |
| D01 | beneficio_mensal (crítica) | Funil do app: contas recuperadas x margem média | Diretora de Varejo Digital | com origem |
| D01 | meses_implantacao | a confirmar | Diretora de Varejo Digital | a confirmar |
| D03 | custo (crítica) | Proposta de fornecedor | Gerente de Operações | com origem |
| D03 | beneficio_mensal (crítica) | Custo mensal de 4 analistas | Gerente de Operações | com origem |
| D03 | meses_implantacao | Proposta de fornecedor | Gerente de Operações | com origem |
| D06 | custo (crítica) | Estimativa do time de engenharia | Diretor de Crédito | com origem |
| D06 | beneficio_mensal (crítica) | a confirmar | Diretor de Crédito | a confirmar |
| D06 | meses_implantacao | a confirmar | Diretor de Crédito | a confirmar |

Devolutivas prontas para envio: 1 (ver `devolutivas.md`). Premissas em `premissas.csv`.

Os agentes preparam; a decisão é da alçada indicada. Trilha completa em `trilha.jsonl`.

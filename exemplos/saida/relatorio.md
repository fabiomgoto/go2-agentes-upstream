# Relatório do upstream (política 0.2-exemplo)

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
| Demanda | VPL conservador | VPL base | VPL otimista | Payback base | Alçada |
|---|---|---|---|---|---|
| D01 | R$ 352.843 | R$ 988.072 | R$ 1.464.494 | 14 meses | B: Dono do portfólio decide |
| D03 | R$ 284.918 | R$ 534.863 | R$ 722.322 | 7 meses | A: Segue direto, com registro |
| D06 | R$ 483.924 | R$ 1.606.539 | R$ 2.448.501 | 16 meses | C: Comitê decide, com patrocinador nomeado |

Os agentes preparam; a decisão é da alçada indicada. Trilha completa em `trilha.jsonl`.

# Agentes de IA no upstream · v0.1

**Do discovery à decisão de investimento.** Três agentes e uma política que preparam a decisão de portfólio, sem tirar a decisão das pessoas.

> O agente aplica a política. O comitê decide o que exige julgamento.
> Como no crédito: o motor aplica a política; o comitê a define e julga as exceções.

## Fluxo

```
Ideias e demandas (discovery, clientes, dados, estratégia)
        │
        ▼
  1. Agente de Triagem ──► 2. Agente de Priorização ──► 3. Agente de Business Case
        │                                                        │
        └──────────────── Política de investimento ◄─────────────┘
                                   │
                ┌──────────────────┴──────────────────┐
                ▼                                     ▼
   Dentro da política e da alçada          Maior valor ou risco
   segue direto, com auditoria             comitê decide, com patrocinador nomeado
```

## Arquivos

| Arquivo | Papel |
|---|---|
| [00-politica-de-investimento.md](00-politica-de-investimento.md) | Regras escritas e versionadas pelo comitê. Os agentes só aplicam. |
| [01-agente-triagem.md](01-agente-triagem.md) | Organiza, agrupa e enriquece as demandas. |
| [02-agente-priorizacao.md](02-agente-priorizacao.md) | Propõe a ordem com justificativa rastreável. |
| [03-agente-business-case.md](03-agente-business-case.md) | Prepara a decisão com premissas à vista e critério de parada. |

## Princípios

1. **Critério antes do agente:** a política existe antes de o primeiro agente rodar.
2. **Agente prepara, pessoa decide:** nenhuma aprovação é automática fora da alçada definida.
3. **Nenhum número sem origem:** dado ausente vira premissa a confirmar, com dono.
4. **Trilha de auditoria:** toda recomendação fica registrada com os dados que a sustentaram.
5. **Ciclo fechado:** o resultado medido volta para calibrar os agentes e a política.

## Como usar

São definições em Markdown, independentes de ferramenta. Servem de ponto de partida para configurar agentes em Claude, Copilot, BMAD ou outra plataforma. Preencha a política com os objetivos, alçadas e limites da sua empresa antes de usar.

## Status

Versão inicial para discussão. Sugestões são bem-vindas nas issues.

---

**Fabio Goto** · Transformação com IA · da estratégia à execução

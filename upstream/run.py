"""Roda o fluxo completo: python -m upstream.run [demandas.yaml] [saida]"""
import sys, os, yaml
from upstream import politica as pol, triagem, priorizacao, business_case, devolutiva, premissas as prem
from upstream.auditoria import Trilha

def brl(v):
    return "R$ " + f"{v:,.0f}".replace(",", ".")

def executar(demandas_path="exemplos/demandas.yaml", saida="exemplos/saida", politica_path="politica/politica.yaml", top=3):
    p = pol.carregar(politica_path)
    trilha = Trilha(p["versao"])
    demandas = yaml.safe_load(open(demandas_path, encoding="utf-8"))["demandas"]
    t = triagem.triar(demandas, p, trilha)
    pr = priorizacao.priorizar(t["prontas"], p, trilha)
    cases = [business_case.montar(d, p, trilha) for d in pr["ranking"][:top]]
    os.makedirs(saida, exist_ok=True)
    trilha.salvar(os.path.join(saida, "trilha.jsonl"))
    devs = [devolutiva.escrever(d, p) for d in t["devolvidas"]]
    with open(os.path.join(saida, "devolutivas.md"), "w", encoding="utf-8") as f:
        f.write("# Devolutivas aos solicitantes\n\n" + ("\n\n---\n\n".join(f"**{m['assunto']}**\n\n{m['corpo']}" for m in devs) or "Nenhuma.") + "\n")
    todas = [x for c in cases for x in c["premissas"]]
    prem.salvar_csv(todas, os.path.join(saida, "premissas.csv"))
    L = [f"# Relatório do upstream (política {p['versao']})", "",
         "## 1. Triagem", f"- Prontas: {', '.join(d['id'] for d in t['prontas']) or 'nenhuma'}",
         f"- Agrupadas como duplicadas: {', '.join(f'{a} → {b}' for a,b in t['agrupadas'].items()) or 'nenhuma'}",
         f"- Devolvidas: {', '.join(d['id'] + ' (falta: ' + ', '.join(d['pendencias']) + ')' for d in t['devolvidas']) or 'nenhuma'}",
         f"- Obrigatórias (trilha própria): {', '.join(d['id'] for d in t['obrigatorias']) or 'nenhuma'}", "",
         "## 2. Priorização", "| Posição | Demanda | Pontuação |", "|---|---|---|"]
    L += [f"| {d['posicao']} | {d['id']} · {d['titulo']} | {d['pontuacao']} |" for d in pr["ranking"]]
    s = pr["sensibilidade"]
    L += ["", f"Teste de sensibilidade (pesos ±20%): {'1º lugar estável' if s['estavel'] else 'o 1º lugar muda (' + '; '.join(f"{m['peso']} {m['variacao']:+.0%} → {m['novo_lider']}" for m in s['mudancas']) + '). Empate técnico: levar à pessoa responsável'}.", "",
          "## 3. Business cases", "| Demanda | VPL conservador | VPL base | VPL otimista | Payback base | Alçada | Status |", "|---|---|---|---|---|---|---|"]
    for c in cases:
        f = c["financeiro"]
        pb = f["base"]["payback_meses"]
        L.append(f"| {c['id']} | {brl(f['conservador']['vpl'])} | {brl(f['base']['vpl'])} | {brl(f['otimista']['vpl'])} | {str(pb) + ' meses' if pb else 'sem retorno'} | {c['alcada']}: {c['motivo_alcada']} | {c['status']} |")
    L += ["", "## 4. Premissas", "| Demanda | Premissa | Origem | Dono | Status |", "|---|---|---|---|---|"]
    L += [f"| {x['demanda']} | {x['premissa']}{' (crítica)' if x['critica'] else ''} | {x['origem']} | {x['dono']} | {x['status']} |" for x in todas]
    L += ["", f"Devolutivas prontas para envio: {len(devs)} (ver `devolutivas.md`). Premissas em `premissas.csv`."]
    L += ["", "Os agentes preparam; a decisão é da alçada indicada. Trilha completa em `trilha.jsonl`."]
    open(os.path.join(saida, "relatorio.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    return {"triagem": t, "priorizacao": pr, "cases": cases, "devolutivas": devs}

if __name__ == "__main__":
    executar(*sys.argv[1:3])
    print("Relatório gerado em exemplos/saida/relatorio.md")

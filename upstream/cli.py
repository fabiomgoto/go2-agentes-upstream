"""Linha de comando usada pelos agentes (e por pessoas).

    python -m upstream.cli validar     exemplos/demandas.yaml
    python -m upstream.cli triagem     exemplos/demandas.yaml
    python -m upstream.cli priorizacao exemplos/demandas.yaml
    python -m upstream.cli business-case exemplos/demandas.yaml --top 3
    python -m upstream.cli tudo        exemplos/demandas.yaml --saida exemplos/saida

Saída em JSON no terminal (exceto `tudo`, que grava o relatório)."""
import argparse, json, sys, yaml
from upstream import politica as pol, triagem, priorizacao, business_case, devolutiva
from upstream.auditoria import Trilha
from upstream.run import executar

FAIXAS = {"baixo", "medio", "alto"}
NIVEIS = {"nenhuma", "baixa", "media", "alta"}

def validar(demandas, politica):
    """Confere o formato de cada demanda antes de qualquer agente usar. Devolve lista de erros."""
    erros, ids = [], set()
    objs = set(politica["objetivos"])
    for i, d in enumerate(demandas):
        ref = d.get("id", f"#{i+1}")
        if not d.get("id"): erros.append(f"{ref}: sem id")
        elif d["id"] in ids: erros.append(f"{ref}: id repetido")
        ids.add(d.get("id"))
        for k, v in (d.get("objetivos") or {}).items():
            if k not in objs: erros.append(f"{ref}: objetivo {k} não existe na política")
            if v not in NIVEIS: erros.append(f"{ref}: aderência '{v}' inválida (use {sorted(NIVEIS)})")
        for c in ("valor", "esforco", "risco"):
            if c in d and d[c] not in FAIXAS: erros.append(f"{ref}: {c} '{d[c]}' inválido (use {sorted(FAIXAS)})")
        for c in ("custo", "beneficio_mensal", "meses_implantacao"):
            if c in d and (not isinstance(d[c], (int, float)) or d[c] < 0):
                erros.append(f"{ref}: {c} deve ser número maior ou igual a zero")
    return erros

def _carregar(arq):
    return yaml.safe_load(open(arq, encoding="utf-8"))["demandas"]

def main(argv=None):
    ap = argparse.ArgumentParser(prog="upstream")
    ap.add_argument("comando", choices=["validar", "triagem", "priorizacao", "business-case", "tudo"])
    ap.add_argument("demandas")
    ap.add_argument("--politica", default="politica/politica.yaml")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--saida", default="exemplos/saida")
    a = ap.parse_args(argv)
    p = pol.carregar(a.politica)
    dem = _carregar(a.demandas)
    erros = validar(dem, p)
    if a.comando == "validar" or erros:
        print(json.dumps({"valido": not erros, "erros": erros}, ensure_ascii=False, indent=1))
        return 0 if not erros else 1
    if a.comando == "tudo":
        executar(a.demandas, a.saida, a.politica, a.top)
        print(json.dumps({"relatorio": f"{a.saida}/relatorio.md"}, ensure_ascii=False))
        return 0
    tr = Trilha(p["versao"])
    t = triagem.triar(dem, p, tr)
    if a.comando == "triagem":
        out = {"prontas": [d["id"] for d in t["prontas"]], "agrupadas": t["agrupadas"],
               "obrigatorias": [d["id"] for d in t["obrigatorias"]],
               "devolvidas": [devolutiva.escrever(d, p) for d in t["devolvidas"]]}
    else:
        pr = priorizacao.priorizar(t["prontas"], p, tr)
        if a.comando == "priorizacao":
            out = {"ranking": [{"id": d["id"], "titulo": d["titulo"], "pontuacao": d["pontuacao"]} for d in pr["ranking"]],
                   "sensibilidade": pr["sensibilidade"], "sem_estimativa": pr["sem_estimativa"]}
        else:
            out = {"business_cases": [business_case.montar(d, p, tr) for d in pr["ranking"][:a.top]]}
    out["politica"] = p["versao"]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0

if __name__ == "__main__":
    sys.exit(main())

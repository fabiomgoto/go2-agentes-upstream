def aderencia(d, politica, pesos=None):
    """0 a 5: aderência ponderada aos objetivos da política."""
    f = politica["faixas"]["aderencia"]
    pesos = pesos or {k: o["peso"] for k, o in politica["objetivos"].items()}
    return sum(pesos[k] * f[v] for k, v in d.get("objetivos", {}).items() if k in pesos)

def pontuar(d, politica, pesos=None):
    """Skill pontuar-oportunidade: (aderência x valor) / esforço, normalizado de 0 a 100."""
    fv, fe = politica["faixas"]["valor"], politica["faixas"]["esforco"]
    bruto = aderencia(d, politica, pesos) * fv[d["valor"]] / fe[d["esforco"]]
    maximo = 5 * 5 / 1
    return round(100 * bruto / maximo, 1)

def ranking(demandas, politica, pesos=None):
    return sorted(demandas, key=lambda d: (-pontuar(d, politica, pesos), d["id"]))

def sensibilidade(demandas, politica, variacao=0.2):
    """Skill teste-de-sensibilidade: varia cada peso em ±variacao e verifica se o 1º lugar muda."""
    base = {k: o["peso"] for k, o in politica["objetivos"].items()}
    if not demandas:
        return {"lider": None, "estavel": True, "mudancas": []}
    lider = ranking(demandas, politica)[0]["id"]
    mudancas = []
    for k in base:
        for sinal in (-1, 1):
            p = dict(base); p[k] = max(0.0, p[k] * (1 + sinal * variacao))
            s = sum(p.values()); p = {a: b / s for a, b in p.items()}
            novo = ranking(demandas, politica, p)[0]["id"]
            if novo != lider:
                mudancas.append({"peso": k, "variacao": sinal * variacao, "novo_lider": novo})
    return {"lider": lider, "estavel": not mudancas, "mudancas": mudancas}

def precisa_estimativa(d):
    return [c for c in ("valor", "esforco") if not d.get(c)]

def priorizar(prontas, politica, trilha):
    sem = [d for d in prontas if precisa_estimativa(d)]
    for d in sem:
        trilha.registrar("priorizacao", d["id"], "sem estimativa", "faltam faixas para pontuar", {"faltando": precisa_estimativa(d)})
    prontas = [d for d in prontas if not precisa_estimativa(d)]
    r = ranking(prontas, politica)
    for i, d in enumerate(r, 1):
        d["pontuacao"] = pontuar(d, politica)
        d["posicao"] = i
        trilha.registrar("priorizacao", d["id"], f"posicao {i}", "pontuação pela política", {"pontuacao": d["pontuacao"]})
    return {"ranking": r, "sensibilidade": sensibilidade(prontas, politica),
            "sem_estimativa": [{"id": d["id"], "faltando": precisa_estimativa(d)} for d in sem]}

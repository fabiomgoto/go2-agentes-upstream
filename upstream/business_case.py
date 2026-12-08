from upstream import premissas as prem

CENARIOS = {"conservador": 0.6, "base": 1.0, "otimista": 1.3}

def fluxo(d, politica, fator):
    """Fluxo mensal: custo no mês 0, benefício a partir do fim da implantação."""
    h = politica["retorno"]["horizonte_meses"]
    f = [-float(d.get("custo", 0))] + [0.0] * h
    for m in range(d.get("meses_implantacao", 0) + 1, h + 1):
        f[m] = d.get("beneficio_mensal", 0) * fator
    return f

def vpl(f, taxa_anual):
    tm = (1 + taxa_anual) ** (1 / 12) - 1
    return round(sum(v / (1 + tm) ** m for m, v in enumerate(f)), 2)

def payback(f):
    acum = 0.0
    for m, v in enumerate(f):
        acum += v
        if acum >= 0 and m > 0:
            return m
    return None

def modelo_financeiro(d, politica):
    """Skill modelo-financeiro: VPL e payback em três cenários."""
    out = {}
    for nome, fator in CENARIOS.items():
        f = fluxo(d, politica, fator)
        out[nome] = {"vpl": vpl(f, politica["retorno"]["taxa_desconto_anual"]), "payback_meses": payback(f)}
    return out

def dentro_da_politica(fin, politica):
    b, r = fin["base"], politica["retorno"]
    return b["vpl"] >= r["vpl_minimo"] and b["payback_meses"] is not None and b["payback_meses"] <= r["payback_max_meses"]

def enquadrar_alcada(d, fin, politica):
    """Skill enquadrar-alçada: fora da política sempre vai à alçada máxima."""
    if not dentro_da_politica(fin, politica):
        return "C", "fora da política de retorno"
    for nome, a in politica["alcadas"].items():
        if "custo_max" not in a:
            return nome, a["descricao"]
        if d.get("custo", float("inf")) <= a["custo_max"] and d.get("risco", "alto") in a["riscos_permitidos"]:
            return nome, a["descricao"]
    return "C", politica["alcadas"]["C"]["descricao"]

def criterio_parada(d, politica):
    """Skill critério-de-parada."""
    p = politica["parada"]
    return {"metrica": d.get("problema", ""),
            "primeira_evidencia_ate_mes": d.get("meses_implantacao", 0) + p["prazo_primeira_evidencia_meses"],
            "se_nao_vier": p["acao_se_nao_vier"]}

def montar(d, politica, trilha):
    fin = modelo_financeiro(d, politica)
    alc, motivo = enquadrar_alcada(d, fin, politica)
    ps = prem.registrar(d, politica)
    bloqueio = prem.pendentes_criticas(ps)
    status = "aguardando premissas" if bloqueio else "pronto para decisão"
    bc = {"id": d["id"], "titulo": d["titulo"], "financeiro": fin, "alcada": alc,
          "motivo_alcada": motivo, "parada": criterio_parada(d, politica),
          "premissas": ps, "status": status, "bloqueio": bloqueio,
          "patrocinador": d.get("patrocinador", "a nomear")}
    trilha.registrar("business_case", d["id"], f"alcada {alc}", motivo, {"vpl_base": fin["base"]["vpl"]})
    trilha.registrar("business_case", d["id"], status,
                     "premissas críticas sem origem: " + ", ".join(bloqueio) if bloqueio else "todas as premissas críticas com origem")
    return bc

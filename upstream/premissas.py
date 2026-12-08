import csv

def registrar(d, politica):
    """Skill registro-de-premissas: cada número com origem, dono, confiança e status."""
    cfg = politica["premissas"]
    origens = d.get("origens", {})
    dono = d.get("patrocinador") or d.get("solicitante") or "a definir"
    out = []
    for campo in cfg["criticas"] + cfg["outras"]:
        critica = campo in cfg["criticas"]
        if campo not in d and not critica:
            continue
        origem = origens.get(campo) if campo in d else None
        out.append({"demanda": d["id"], "premissa": campo, "valor": d.get(campo, "ausente"),
                    "critica": critica,
                    "origem": origem or "a confirmar",
                    "confianca": "media" if origem else "baixa",
                    "dono": dono,
                    "status": "com origem" if origem else "a confirmar"})
    return out

def pendentes_criticas(premissas):
    return [p["premissa"] for p in premissas if p["critica"] and p["status"] == "a confirmar"]

def salvar_csv(premissas, caminho):
    campos = ["demanda", "premissa", "valor", "critica", "origem", "confianca", "dono", "status"]
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(premissas)

def escrever(d, politica):
    """Skill devolutiva: mensagem ao solicitante dizendo exatamente o que falta e como preencher."""
    m = politica["devolutiva"]
    falt = d.get("pendencias", [])
    orient = "\n".join("- " + m["orientacoes"].get(c, c) for c in falt)
    campos = dict(id=d.get("id", ""), titulo=d.get("titulo", "(sem título)"),
                  solicitante=d.get("solicitante") or "solicitante",
                  faltando=", ".join(m["orientacoes"].get(c, c).split(":")[0] for c in falt), orientacoes=orient)
    return {"id": d.get("id"), "assunto": m["assunto"].format(**campos),
            "corpo": m["corpo"].format(**campos).strip()}

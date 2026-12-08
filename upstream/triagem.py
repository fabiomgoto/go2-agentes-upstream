import re, unicodedata
from difflib import SequenceMatcher

STOP = {"de","da","do","das","dos","a","o","as","os","e","em","no","na","para","pelo","pela","com","sem","100"}

def _norm(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return [w for w in re.findall(r"[a-z]+", t) if w not in STOP]

def similaridade(a, b):
    """0 a 1, combinando palavras em comum e sequência de caracteres."""
    wa, wb = set(_norm(a)), set(_norm(b))
    jacc = len(wa & wb) / max(1, len(wa | wb))
    seq = SequenceMatcher(None, " ".join(sorted(wa)), " ".join(sorted(wb))).ratio()
    return round(0.5 * jacc + 0.5 * seq, 3)

def verificar_entrada(d, politica):
    """Skill critérios-de-entrada: devolve a lista do que falta."""
    return [c for c in politica["entrada"]["campos"] if not d.get(c)]

def agrupar_duplicadas(demandas, limiar=0.55):
    """Skill agrupar-duplicadas: mantém a primeira e anexa as parecidas."""
    principais, mapa = [], {}
    for d in demandas:
        texto = d["titulo"] + " " + d.get("problema", "")
        alvo = next((p for p in principais
                     if similaridade(texto, p["titulo"] + " " + p.get("problema", "")) >= limiar), None)
        if alvo:
            alvo.setdefault("agrupadas", []).append(d["id"])
            for k, v in d.get("objetivos", {}).items():
                alvo["objetivos"].setdefault(k, v)
            mapa[d["id"]] = alvo["id"]
        else:
            principais.append(dict(d, objetivos=dict(d.get("objetivos", {}))))
    return principais, mapa

def triar(demandas, politica, trilha):
    principais, mapa = agrupar_duplicadas(demandas)
    for dup, alvo in mapa.items():
        trilha.registrar("triagem", dup, "agrupada", f"duplicada de {alvo}")
    prontas, devolvidas, obrigatorias = [], [], []
    for d in principais:
        faltando = verificar_entrada(d, politica)
        if faltando:
            d["pendencias"] = faltando
            devolvidas.append(d)
            trilha.registrar("triagem", d["id"], "devolvida", "faltam campos", {"faltando": faltando})
        elif d.get("obrigatoria"):
            obrigatorias.append(d)
            trilha.registrar("triagem", d["id"], "obrigatoria", "trilha própria, fora do ranking de retorno")
        else:
            prontas.append(d)
            trilha.registrar("triagem", d["id"], "pronta", "critérios de entrada atendidos")
    return {"prontas": prontas, "devolvidas": devolvidas, "obrigatorias": obrigatorias, "agrupadas": mapa}

import json, datetime

class Trilha:
    """Skill trilha-de-auditoria: registra cada decisão do agente com a base usada."""
    def __init__(self, versao_politica):
        self.versao = versao_politica
        self.registros = []

    def registrar(self, agente, demanda_id, acao, motivo, dados=None):
        self.registros.append({
            "quando": datetime.datetime.now().isoformat(timespec="seconds"),
            "agente": agente, "demanda": demanda_id, "acao": acao,
            "motivo": motivo, "dados": dados or {}, "politica": self.versao,
        })

    def salvar(self, caminho):
        with open(caminho, "w", encoding="utf-8") as f:
            for r in self.registros:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

import pytest, yaml
from upstream import politica as pol, triagem, priorizacao, business_case
from upstream.auditoria import Trilha
from upstream.run import executar

P = pol.carregar()
DEM = yaml.safe_load(open("exemplos/demandas.yaml", encoding="utf-8"))["demandas"]

def T(): return Trilha(P["versao"])

# Política
def test_politica_recusa_pesos_que_nao_somam_1(tmp_path):
    ruim = dict(P, objetivos={"OE1": {"nome": "x", "peso": 0.9}})
    f = tmp_path / "p.yaml"; f.write_text(yaml.safe_dump(ruim), encoding="utf-8")
    with pytest.raises(ValueError):
        pol.carregar(str(f))

# Triagem
def test_duplicadas_sao_agrupadas():
    _, mapa = triagem.agrupar_duplicadas(DEM)
    assert mapa == {"D02": "D01"}

def test_duplicada_soma_objetivos():
    principais, _ = triagem.agrupar_duplicadas(DEM)
    d01 = next(d for d in principais if d["id"] == "D01")
    assert d01["agrupadas"] == ["D02"] and "OE3" in d01["objetivos"]

def test_demandas_diferentes_nao_agrupam():
    assert triagem.similaridade("Robô para conciliação de boletos", "Novo portal institucional") < 0.3

def test_incompleta_e_devolvida_com_o_que_falta():
    r = triagem.triar(DEM, P, T())
    assert [(d["id"], d["pendencias"]) for d in r["devolvidas"]] == [("D05", ["evidencia"])]

def test_obrigatoria_fica_fora_do_ranking():
    r = triagem.triar(DEM, P, T())
    assert [d["id"] for d in r["obrigatorias"]] == ["D04"]
    assert "D04" not in [d["id"] for d in r["prontas"]]

# Priorização
def test_pontuacao_entre_0_e_100():
    for d in DEM:
        if d.get("objetivos") and d.get("valor"):
            assert 0 <= priorizacao.pontuar(d, P) <= 100

def test_menor_esforco_pontua_mais():
    a = {"objetivos": {"OE1": "alta"}, "valor": "alto", "esforco": "baixo"}
    b = dict(a, esforco="alto")
    assert priorizacao.pontuar(a, P) > priorizacao.pontuar(b, P)

def test_sensibilidade_detecta_empate_tecnico():
    prontas = triagem.triar(DEM, P, T())["prontas"]
    s = priorizacao.sensibilidade(prontas, P)
    assert s["lider"] == "D01" and not s["estavel"]

def test_lider_claro_e_estavel():
    forte = {"id": "X", "objetivos": {"OE1": "alta", "OE2": "alta", "OE3": "alta"}, "valor": "alto", "esforco": "baixo"}
    fraco = {"id": "Y", "objetivos": {"OE3": "baixa"}, "valor": "baixo", "esforco": "alto"}
    assert priorizacao.sensibilidade([fraco, forte], P)["estavel"]

# Business case
def test_payback_e_vpl_de_caso_conhecido():
    d = {"custo": 90000, "beneficio_mensal": 22000, "meses_implantacao": 2}
    fin = business_case.modelo_financeiro(d, P)
    assert fin["base"]["payback_meses"] == 7
    assert fin["conservador"]["vpl"] < fin["base"]["vpl"] < fin["otimista"]["vpl"]

def test_sem_beneficio_nao_tem_payback():
    fin = business_case.modelo_financeiro({"custo": 100, "beneficio_mensal": 0}, P)
    assert fin["base"]["payback_meses"] is None

def test_alcadas():
    d03 = next(d for d in DEM if d["id"] == "D03")
    d06 = next(d for d in DEM if d["id"] == "D06")
    for d, esperada in [(d03, "A"), (d06, "C")]:
        fin = business_case.modelo_financeiro(d, P)
        assert business_case.enquadrar_alcada(d, fin, P)[0] == esperada

def test_fora_da_politica_vai_ao_comite():
    d = {"custo": 50000, "risco": "baixo", "beneficio_mensal": 500, "meses_implantacao": 1}
    fin = business_case.modelo_financeiro(d, P)
    assert business_case.enquadrar_alcada(d, fin, P) == ("C", "fora da política de retorno")

# Ponta a ponta
def test_fluxo_completo_gera_relatorio_e_trilha(tmp_path):
    r = executar(saida=str(tmp_path))
    assert [c["id"] for c in r["cases"]] == ["D01", "D03", "D06"]
    assert (tmp_path / "relatorio.md").exists()
    linhas = (tmp_path / "trilha.jsonl").read_text(encoding="utf-8").strip().splitlines()
    assert len(linhas) >= 10

# v0.3 · Devolutiva
from upstream import devolutiva, premissas as prem

def test_devolutiva_diz_o_que_falta_e_como_preencher():
    d05 = triagem.triar(DEM, P, T())["devolvidas"][0]
    m = devolutiva.escrever(d05, P)
    assert "D05" in m["assunto"]
    assert "Falta: Evidência." in m["corpo"] and "com a fonte" in m["corpo"]
    assert m["corpo"].startswith("Olá, Marketing.")

def test_devolutiva_sem_solicitante_nao_quebra():
    m = devolutiva.escrever({"id": "X", "titulo": "Y", "pendencias": ["solicitante"]}, P)
    assert "Solicitante:" in m["corpo"]

# v0.3 · Premissas
def _d(i): return next(d for d in DEM if d["id"] == i)

def test_premissa_sem_origem_fica_a_confirmar_com_dono():
    ps = prem.registrar(_d("D06"), P)
    ben = next(p for p in ps if p["premissa"] == "beneficio_mensal")
    assert ben["status"] == "a confirmar" and ben["confianca"] == "baixa"
    assert ben["dono"] == "Diretor de Crédito"

def test_premissa_critica_pendente_bloqueia_decisao():
    bc = business_case.montar(_d("D06"), P, T())
    assert bc["status"] == "aguardando premissas" and bc["bloqueio"] == ["beneficio_mensal"]

def test_premissa_nao_critica_pendente_nao_bloqueia():
    bc = business_case.montar(_d("D01"), P, T())
    assert bc["status"] == "pronto para decisão"
    assert any(p["premissa"] == "meses_implantacao" and p["status"] == "a confirmar" for p in bc["premissas"])

def test_todas_com_origem_fica_pronto():
    assert business_case.montar(_d("D03"), P, T())["status"] == "pronto para decisão"

def test_saidas_v03_geradas(tmp_path):
    r = executar(saida=str(tmp_path))
    assert len(r["devolutivas"]) == 1
    assert (tmp_path / "devolutivas.md").read_text(encoding="utf-8").count("D05") >= 1
    linhas = (tmp_path / "premissas.csv").read_text(encoding="utf-8").strip().splitlines()
    assert linhas[0].startswith("demanda,premissa") and len(linhas) == 1 + 9

# v0.4 · CLI e validação usadas pelos agentes
import json
from upstream import cli

def test_validar_exemplo_sem_erros():
    assert cli.validar(DEM, P) == []

def test_validar_aponta_formato_errado():
    ruins = [{"id": "A", "valor": "enorme", "custo": -1, "objetivos": {"OE9": "alta"}}, {"id": "A"}]
    erros = cli.validar(ruins, P)
    assert any("valor 'enorme'" in e for e in erros)
    assert any("custo deve ser" in e for e in erros)
    assert any("OE9" in e for e in erros)
    assert any("id repetido" in e for e in erros)

def test_cli_priorizacao_devolve_json(capsys):
    assert cli.main(["priorizacao", "exemplos/demandas.yaml"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["ranking"][0]["id"] == "D01" and out["sensibilidade"]["estavel"] is False

def test_cli_business_case_devolve_status(capsys):
    cli.main(["business-case", "exemplos/demandas.yaml"])
    out = json.loads(capsys.readouterr().out)
    st = {c["id"]: c["status"] for c in out["business_cases"]}
    assert st == {"D01": "pronto para decisão", "D03": "pronto para decisão", "D06": "aguardando premissas"}

def test_cli_recusa_arquivo_invalido(tmp_path, capsys):
    f = tmp_path / "d.yaml"
    f.write_text("demandas:\n  - {id: X, valor: enorme}\n", encoding="utf-8")
    assert cli.main(["triagem", str(f)]) == 1

def test_subagentes_e_skills_tem_cabecalho():
    import glob, re
    for arq in glob.glob(".claude/agents/*.md") + glob.glob(".claude/skills/*/SKILL.md"):
        cab = open(arq, encoding="utf-8").read().split("---")[1]
        assert re.search(r"^name: \S+", cab, re.M) and re.search(r"^description: .+", cab, re.M), arq

def test_pedidos_em_texto_seguem_regras(capsys):
    assert cli.main(["triagem", "exemplos/pedidos-em-texto.yaml"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["prontas"] == [] and {d["id"] for d in out["devolvidas"]} == {"T01", "T02", "T03"}
    falta = {d["id"]: d["corpo"].split("Falta: ")[1].split(".")[0] for d in out["devolvidas"]}
    assert falta == {"T01": "Evidência", "T02": "Objetivos", "T03": "Problema, Evidência, Objetivos"}

def test_sem_estimativa_fica_fora_do_ranking():
    d = {"id": "S1", "titulo": "t", "problema": "p", "solicitante": "s", "evidencia": "e", "objetivos": {"OE1": "alta"}}
    r = priorizacao.priorizar([d], P, T())
    assert r["ranking"] == [] and r["sem_estimativa"] == [{"id": "S1", "faltando": ["valor", "esforco"]}]

def test_premissa_critica_ausente_bloqueia():
    bc = business_case.montar({"id": "Z", "titulo": "z", "valor": "alto", "esforco": "baixo", "beneficio_mensal": 1000,
                               "origens": {"beneficio_mensal": "x"}}, P, T())
    assert bc["status"] == "aguardando premissas" and bc["bloqueio"] == ["custo"]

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

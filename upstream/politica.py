import yaml

def carregar(caminho="politica/politica.yaml"):
    """Skill ler-politica: carrega a política e recusa seguir sem ela."""
    with open(caminho, encoding="utf-8") as f:
        p = yaml.safe_load(f)
    soma = round(sum(o["peso"] for o in p["objetivos"].values()), 6)
    if soma != 1.0:
        raise ValueError(f"Pesos dos objetivos somam {soma}, deveriam somar 1.0")
    return p

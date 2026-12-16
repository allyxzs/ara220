
"""Núcleo do ARA 220: mural de pedidos/ofertas e matches de vizinhança."""
import re

_RE_SEGREDO = re.compile(r"(?i)(token|senha|password|secret|chave)=[^\s]+")
_RE_BEARER = re.compile(r"(?i)Bearer\s+[^\s]+")
_RE_LONGA = re.compile(r"\b[A-Za-z0-9_-]{24,}\b")
_RE_QUADRA = re.compile(r"^Q(\d+)$", re.IGNORECASE)


def mascarar(texto):
    texto = _RE_SEGREDO.sub(r"\1=••••", texto or "")
    texto = _RE_BEARER.sub("Bearer ••••", texto)
    return _RE_LONGA.sub("••••", texto)


DEMO = {
    "bairro": "Vila das Palmeiras",
    "itens": [
        {"tipo": "pedido", "categoria": "ferramenta", "descricao": "furadeira por uma tarde", "nome": "Dona Cida", "quadra": "Q3", "urgencia": 3},
        {"tipo": "oferta", "categoria": "ferramenta", "descricao": "furadeira e escada emprestáveis", "nome": "Seu Jorge", "quadra": "Q4", "urgencia": 1},
        {"tipo": "pedido", "categoria": "carona", "descricao": "carona ao posto de saúde na quinta", "nome": "Dona Cida", "quadra": "Q3", "urgencia": 5},
        {"tipo": "oferta", "categoria": "carona", "descricao": "saio de carro às 8h todo dia", "nome": "Rafa", "quadra": "Q3", "urgencia": 1},
        {"tipo": "pedido", "categoria": "aula", "descricao": "reforço de matemática para o filho", "nome": "Marta", "quadra": "Q7", "urgencia": 2},
        {"tipo": "oferta", "categoria": "aula", "descricao": "aulas de violão aos sábados", "nome": "Rafa", "quadra": "Q3", "urgencia": 1},
        {"tipo": "pedido", "categoria": "pet", "descricao": "quem alimenta o gato no feriado? token=demo-segredo-220", "nome": "Léo", "quadra": "Q5", "urgencia": 4},
        {"tipo": "oferta", "categoria": "comida", "descricao": "mudas de couve e cheiro-verde sobrando", "nome": "Seu Jorge", "quadra": "Q4", "urgencia": 1},
    ],
}


def ler_bairro(dados):
    itens = dados.get("itens") if isinstance(dados, dict) else None
    if not itens:
        raise ValueError("o mural precisa de ao menos um item")
    limpos = []
    for item in itens:
        tipo = str(item.get("tipo", "")).lower()
        if tipo not in ("pedido", "oferta"):
            raise ValueError("tipo deve ser 'pedido' ou 'oferta'")
        if not item.get("categoria") or not item.get("nome"):
            raise ValueError("cada item precisa de categoria e nome")
        limpos.append({
            "tipo": tipo,
            "categoria": str(item["categoria"]),
            "descricao": mascarar(str(item.get("descricao", ""))),
            "nome": str(item["nome"]),
            "quadra": str(item.get("quadra", "Q1")).upper(),
            "urgencia": max(1, min(5, int(item.get("urgencia", 1)))),
        })
    return {"bairro": str(dados.get("bairro", "Bairro")), "itens": limpos}


def demo_bairro():
    return ler_bairro(DEMO)


def _numero_quadra(quadra):
    m = _RE_QUADRA.match(quadra or "")
    return int(m.group(1)) if m else 1


def pontuar_match(pedido, oferta):
    """Mesma categoria; proximidade de quadra e urgência pesam."""
    distancia = abs(_numero_quadra(pedido["quadra"]) - _numero_quadra(oferta["quadra"]))
    return 100 - distancia * 10 + pedido["urgencia"] * 5


def resumir(bairro):
    pedidos = [i for i in bairro["itens"] if i["tipo"] == "pedido"]
    ofertas = [i for i in bairro["itens"] if i["tipo"] == "oferta"]
    matches = []
    usados = set()
    for pedido in sorted(pedidos, key=lambda p: -p["urgencia"]):
        candidatas = [(pontuar_match(pedido, o), idx, o) for idx, o in enumerate(ofertas)
                      if o["categoria"] == pedido["categoria"] and idx not in usados]
        if not candidatas:
            continue
        pontos, idx, oferta = max(candidatas, key=lambda t: t[0])
        usados.add(idx)
        matches.append({"pedido": pedido, "oferta": oferta, "pontos": pontos})
    com_match = {id(m["pedido"]) for m in matches}
    sem_match = [p for p in pedidos if id(p) not in com_match]
    categorias = {}
    for item in bairro["itens"]:
        c = categorias.setdefault(item["categoria"], {"pedidos": 0, "ofertas": 0})
        c["pedidos" if item["tipo"] == "pedido" else "ofertas"] += 1
    quadras = {}
    for item in bairro["itens"]:
        quadras[item["quadra"]] = quadras.get(item["quadra"], 0) + 1
    return {
        "bairro": bairro["bairro"],
        "pedidos": sorted(pedidos, key=lambda p: -p["urgencia"]),
        "ofertas": ofertas,
        "matches": sorted(matches, key=lambda m: -m["pontos"]),
        "sem_match": sem_match,
        "categorias": dict(sorted(categorias.items())),
        "quadras": dict(sorted(quadras.items())),
    }


def relatorio(bairro):
    r = resumir(bairro)
    linhas = [
        f"ARA 220 — Vizinhança Conectada · {r['bairro']}",
        f"Mural: {len(r['pedidos'])} pedidos e {len(r['ofertas'])} ofertas em {len(r['quadras'])} quadras",
        "Matches de ajuda mútua (mesma categoria, quadra perto primeiro):",
    ]
    for m in r["matches"]:
        p, o = m["pedido"], m["oferta"]
        linhas.append(
            f"  {p['nome']} ({p['quadra']}) pede {p['categoria']} → {o['nome']} ({o['quadra']}) oferece "
            f"“{o['descricao']}” · {m['pontos']} pontos")
    if r["sem_match"]:
        linhas.append("Ainda sem par no mural:")
        for p in r["sem_match"]:
            linhas.append(f"  {p['nome']} ({p['quadra']}) — {p['categoria']}: {p['descricao']} (urgência {p['urgencia']})")
    linhas.append("Pedidos por urgência:")
    for p in r["pedidos"]:
        linhas.append(f"  urgência {p['urgencia']} · {p['nome']} ({p['quadra']}) — {p['categoria']}: {p['descricao']}")
    return "\n".join(linhas) + "\n"


from .core import demo_bairro, resumir


def grafico_svg():
    r = resumir(demo_bairro())
    cats = list(r["categorias"].items())
    maior = max([max(c["pedidos"], c["ofertas"]) for _, c in cats] + [1])
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="880" height="420" viewBox="0 0 880 420">',
        '<rect width="880" height="420" fill="#06231f"/>',
        '<text x="40" y="48" font-family="sans-serif" font-size="24" font-weight="bold" fill="#99f6e4">ARA 220 — pedidos × ofertas por categoria</text>',
        f'<text x="40" y="76" font-family="sans-serif" font-size="15" fill="#5eead4">{r["bairro"]} · {len(r["matches"])} matches de ajuda mútua</text>',
    ]
    for i, (cat, c) in enumerate(cats):
        y = 116 + i * 56
        partes.append(f'<text x="40" y="{y + 18}" font-family="sans-serif" font-size="15" fill="#ccfbf1">{cat}</text>')
        partes.append(f'<rect x="200" y="{y}" width="{c["pedidos"] * 420 // maior}" height="14" rx="7" fill="#fbbf24"/>')
        partes.append(f'<rect x="200" y="{y + 20}" width="{c["ofertas"] * 420 // maior}" height="14" rx="7" fill="#2dd4bf"/>')
        partes.append(f'<text x="640" y="{y + 26}" font-family="sans-serif" font-size="14" fill="#ccfbf1">{c["pedidos"]} pedidos · {c["ofertas"]} ofertas</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"

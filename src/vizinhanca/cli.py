
import json
import sys

from . import __version__
from .core import demo_bairro, ler_bairro, relatorio
from .grafico import grafico_svg
from .web import criar_servidor


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else ""
    try:
        if cmd in ("--version", "versao"):
            print(f"ara220 {__version__}")
        elif cmd == "demo":
            sys.stdout.write(relatorio(demo_bairro()))
        elif cmd == "mural":
            if len(args) < 2:
                raise ValueError("uso: ara220 mural <bairro.json>")
            with open(args[1], encoding="utf-8") as f:
                sys.stdout.write(relatorio(ler_bairro(json.load(f))))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8", newline="\n") as f:
                    f.write(svg)
                print(f"gráfico escrito em {args[1]}")
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            servidor = criar_servidor(2200)
            print("ARA 220 em http://127.0.0.1:2200 (Ctrl+C para parar)")
            servidor.serve_forever()
        else:
            print("ARA 220 — Vizinhança Conectada\nuso: ara220 <demo|mural <bairro.json>|grafico [destino.svg]|serve|--version>")
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0

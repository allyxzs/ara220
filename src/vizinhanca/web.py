
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import demo_bairro, ler_bairro, resumir
from .pagina import PAGINA


def _handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _enviar(self, status, tipo, corpo):
            dados = corpo.encode("utf-8") if isinstance(corpo, str) else corpo
            self.send_response(status)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)

        def do_GET(self):
            if self.path == "/api/health":
                self._enviar(200, "application/json", '{"ok":true,"agente":"ara220","porta":2200}')
            elif self.path == "/api/demo":
                self._enviar(200, "application/json", json.dumps(resumir(demo_bairro()), ensure_ascii=False))
            elif self.path == "/":
                self._enviar(200, "text/html; charset=utf-8", PAGINA)
            else:
                self._enviar(404, "application/json", '{"erro":"rota não encontrada"}')

        def do_POST(self):
            if self.path != "/api/mural":
                self._enviar(404, "application/json", '{"erro":"rota não encontrada"}')
                return
            tamanho = int(self.headers.get("Content-Length") or 0)
            try:
                dados = json.loads(self.rfile.read(tamanho) or b"{}")
                resultado = resumir(ler_bairro(dados))
                self._enviar(200, "application/json", json.dumps(resultado, ensure_ascii=False))
            except (ValueError, json.JSONDecodeError) as e:
                self._enviar(400, "application/json", json.dumps({"erro": str(e)}, ensure_ascii=False))

    return Handler


def criar_servidor(porta=2200):
    return ThreadingHTTPServer(("127.0.0.1", porta), _handler())

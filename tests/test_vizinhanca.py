
import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from vizinhanca.core import demo_bairro, ler_bairro, mascarar, pontuar_match, relatorio, resumir
from vizinhanca.grafico import grafico_svg
from vizinhanca.web import criar_servidor


class TestNucleo(unittest.TestCase):
    def test_demo_matches(self):
        r = resumir(demo_bairro())
        self.assertEqual(len(r["pedidos"]), 4)
        self.assertEqual(len(r["ofertas"]), 4)
        # ferramenta Q3->Q4, carona Q3->Q3, aula Q7->Q3: 3 matches; pet fica sem par.
        self.assertEqual(len(r["matches"]), 3)
        self.assertEqual([p["categoria"] for p in r["sem_match"]], ["pet"])
        self.assertEqual(r["matches"][0]["pedido"]["categoria"], "carona")

    def test_pontuacao_proximidade(self):
        pedido = {"quadra": "Q3", "urgencia": 5}
        perto = {"quadra": "Q3"}
        longe = {"quadra": "Q9"}
        self.assertGreater(pontuar_match(pedido, perto), pontuar_match(pedido, longe))
        self.assertEqual(pontuar_match(pedido, perto), 125)

    def test_deterministico_e_mascara(self):
        self.assertEqual(relatorio(demo_bairro()), relatorio(demo_bairro()))
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertNotIn("demo-segredo", relatorio(demo_bairro()))
        self.assertEqual(mascarar("Bearer abc123"), "Bearer ••••")

    def test_entrada_invalida(self):
        with self.assertRaises(ValueError):
            ler_bairro({})
        with self.assertRaises(ValueError):
            ler_bairro({"itens": [{"tipo": "grito", "categoria": "x", "nome": "Ana"}]})


class TestServidor(unittest.TestCase):
    def test_rotas(self):
        servidor = criar_servidor(0)
        porta = servidor.server_address[1]
        fio = threading.Thread(target=servidor.serve_forever, daemon=True)
        fio.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/health") as resp:
                health = json.load(resp)
            self.assertEqual(health, {"ok": True, "agente": "ara220", "porta": 2200})
            with urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/demo") as resp:
                demo = json.load(resp)
            self.assertEqual(len(demo["matches"]), 3)
            corpo = json.dumps({"bairro": "Teste", "itens": [
                {"tipo": "pedido", "categoria": "aula", "descricao": "violão", "nome": "Ana", "quadra": "Q1", "urgencia": 2},
                {"tipo": "oferta", "categoria": "aula", "descricao": "dou aulas", "nome": "Beto", "quadra": "Q2", "urgencia": 1},
            ]}).encode()
            req = urllib.request.Request(f"http://127.0.0.1:{porta}/api/mural", data=corpo,
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                post = json.load(resp)
            self.assertEqual(len(post["matches"]), 1)
            with urllib.request.urlopen(f"http://127.0.0.1:{porta}/") as resp:
                pagina = resp.read().decode()
            self.assertIn("Mapa do quarteirão", pagina)
            self.assertIn("Pedidos", pagina)
        finally:
            servidor.shutdown()
            servidor.server_close()


if __name__ == "__main__":
    unittest.main()

import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "engine"))

from validar import validar  # noqa: E402


def ler(caminho):
    return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))


class TestEpisodios(unittest.TestCase):
    def test_todos_os_episodios_sao_validos(self):
        personagens = ler("assets/personagens.json")
        for arquivo in (RAIZ / "episodios").glob("*.json"):
            self.assertEqual(validar(ler(arquivo), personagens), [], arquivo.name)

    def test_rejeita_personagem_fora_do_elenco(self):
        ep = ler("episodios/ep001.json")
        ep["falas"][0]["quem"] = "ninguem"
        self.assertTrue(validar(ep, ler("assets/personagens.json")))


if __name__ == "__main__":
    unittest.main()

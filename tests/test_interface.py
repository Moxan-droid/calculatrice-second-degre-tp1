"""Tests HTTP de l'interface web."""

from http.server import ThreadingHTTPServer
import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from calculatrice.interface import GestionnaireCalculatrice


class TestInterfaceWeb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.serveur = ThreadingHTTPServer(("127.0.0.1", 0), GestionnaireCalculatrice)
        cls.base_url = f"http://127.0.0.1:{cls.serveur.server_port}"
        cls.thread = threading.Thread(target=cls.serveur.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.serveur.shutdown()
        cls.serveur.server_close()
        cls.thread.join(timeout=2)

    def test_page_accueil_contient_le_formulaire(self):
        with urlopen(f"{self.base_url}/") as reponse:
            page = reponse.read().decode("utf-8")
        self.assertIn("Calculer les solutions", page)
        self.assertIn('id="a"', page)

    def test_api_retourne_les_deux_racines(self):
        requete = Request(
            f"{self.base_url}/api/resoudre",
            data=json.dumps({"a": 1, "b": -3, "c": 2}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(requete) as reponse:
            resultat = json.loads(reponse.read())
        self.assertEqual(resultat["discriminant"], 1)
        self.assertEqual(resultat["racines"], [1.0, 2.0])

    def test_api_refuse_a_egal_zero(self):
        requete = Request(
            f"{self.base_url}/api/resoudre",
            data=json.dumps({"a": 0, "b": 2, "c": 1}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(HTTPError) as erreur:
            urlopen(requete)
        self.assertEqual(erreur.exception.code, 400)
        self.assertIn("différent de 0", erreur.exception.read().decode("utf-8"))


if __name__ == "__main__":
    unittest.main()


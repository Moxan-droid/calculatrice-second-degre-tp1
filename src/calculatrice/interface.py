"""Interface web locale de la calculatrice, sans dépendance externe."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path

from calculatrice.calcul import resoudre


PAGE = Path(__file__).parent / "web" / "index.html"


class GestionnaireCalculatrice(BaseHTTPRequestHandler):
    """Sert la page et expose le calcul sous forme d'API JSON."""

    def do_GET(self) -> None:
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Page introuvable")
            return

        contenu = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(contenu)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(contenu)

    def do_POST(self) -> None:
        if self.path != "/api/resoudre":
            self._envoyer_json({"erreur": "Adresse introuvable."}, 404)
            return

        try:
            longueur = int(self.headers.get("Content-Length", "0"))
            if longueur <= 0 or longueur > 4096:
                raise ValueError("Requête invalide.")
            donnees = json.loads(self.rfile.read(longueur))
            if not isinstance(donnees, dict):
                raise ValueError("Les coefficients doivent être fournis.")

            coefficients = [donnees.get(nom) for nom in ("a", "b", "c")]
            if any(type(valeur) is not int for valeur in coefficients):
                raise ValueError("Saisis un nombre entier pour a, b et c.")

            resultat = resoudre(*coefficients)
            self._envoyer_json(
                {
                    "discriminant": resultat.discriminant,
                    "racines": resultat.racines,
                }
            )
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as erreur:
            self._envoyer_json({"erreur": str(erreur)}, 400)

    def _envoyer_json(self, contenu: dict[str, object], statut: int = 200) -> None:
        corps = json.dumps(contenu, ensure_ascii=False).encode("utf-8")
        self.send_response(statut)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, format: str, *args: object) -> None:
        """Garde les journaux du serveur discrets dans le terminal."""


def lancer() -> None:
    """Lance l'interface web et écoute le port configuré par l'environnement."""
    port = int(os.environ.get("PORT", "8000"))
    serveur = ThreadingHTTPServer(("0.0.0.0", port), GestionnaireCalculatrice)
    print(f"Calculatrice prête sur le port {port}. Ouvre l'aperçu du port dans Codespaces.")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt de la calculatrice.")
    finally:
        serveur.server_close()


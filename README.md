# Calculatrice du second degré

Petite application web en Python qui résout une équation de la forme `ax² + bx + c = 0` à partir de trois coefficients entiers.

## Objectif

Calculer le discriminant `Δ = b² - 4ac`, puis afficher les racines réelles : deux si `Δ > 0`, une si `Δ = 0`, et aucune si `Δ < 0`.

## Technologies

- Python 3.12 ou plus récent
- Bibliothèque standard Python et `unittest` pour les tests
- Construction du paquet avec `build`
- Git et GitHub Actions pour le versionnement et l'intégration continue

## Lancer l'application dans GitHub Codespaces

Ouvre le dépôt dans un Codespace. Dans le terminal intégré, exécute :

```bash
export PYTHONPATH=src
python -m calculatrice
```

Codespaces détecte le port `8000`. Ouvre l'onglet **Ports** puis clique sur l'icône de navigateur pour voir la calculatrice. La page permet de saisir `a`, `b` et `c`, puis affiche le discriminant et les solutions réelles. Le coefficient `a` doit être différent de zéro.

Pour la lancer localement dans PowerShell, depuis la racine du dépôt :

```powershell
$env:PYTHONPATH = "src"
python -m calculatrice
```

## Exécuter les tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

Le workflow GitHub Actions vérifie la syntaxe, construit le paquet Python et exécute les tests sur chaque envoi vers `main` et chaque demande de fusion vers `main`.

## Organisation du code

- `src/calculatrice/calcul.py` : calcul du discriminant et des racines (logique métier).
- `src/calculatrice/interface.py` : serveur web léger et point d'accès au calcul.
- `src/calculatrice/web/index.html` : interface web de saisie et d'affichage.
- `tests/test_calcul.py` : tests des cas `Δ > 0`, `Δ = 0`, `Δ < 0` et des entrées invalides.
- `tests/test_interface.py` : tests HTTP de la page, du calcul et du refus de `a = 0`.
- `.github/workflows/ci.yml` : intégration continue.

## Travail individuel

Le TP est prévu pour un binôme. Pour ce dépôt réalisé seul, les deux responsabilités sont séparées dans des modules distincts : interface et calcul. La revue croisée est remplacée par une auto-revue documentée; aucune validation par un second étudiant n'est revendiquée. Les changements peuvent être développés sur une branche dédiée, puis intégrés après vérification de la liste de contrôle ci-dessous.

## Liste de contrôle de revue

- Les noms des fonctions et variables expliquent leur rôle.
- Les trois cas du discriminant sont traités.
- `a = 0` et les coefficients non entiers sont refusés clairement.
- La logique de calcul est séparée de l'interface.
- Les tests passent, le paquet se construit et la CI est verte.
- L'application peut être lancée depuis la racine avec les instructions ci-dessus.

Les présentations PowerPoint (stratégie de revue et rapport de deux diapositives) sont remises séparément avec le projet.

## Limites connues

Le projet affiche uniquement les solutions réelles, comme demandé. Les solutions complexes lorsque `Δ < 0` ne sont pas calculées.


# Stratégie de revue de code

Contenu source pour la présentation du TP (10 diapositives maximum). Le projet étant réalisé seul, la revue personnelle est décrite comme telle; elle ne remplace pas une validation indépendante par un binôme.

## Diapositive 1 — Calculatrice du second degré

- Application web en Python pour `ax^2 + bx + c = 0`.
- But du TP : pratiquer GitHub, la revue de code, les tests et la CI.
- Travail individuel : responsabilités interface et calcul séparées.

## Diapositive 2 — Périmètre et rôles

- `calcul.py` calcule le discriminant et les racines réelles.
- `interface.py` sert l'interface web et transmet les coefficients à la logique de calcul.
- `tests/test_calcul.py` couvre les cas de calcul et les entrées invalides.
- Hypothèse validée : `a` doit être différent de zéro; les racines complexes sont hors périmètre.

## Diapositive 3 — Workflow Git proposé

- `main` contient une version intégrée et vérifiable.
- `feature/calcul` porte la logique métier et ses tests.
- `feature/interface` porte l'interface web et les interactions utilisateur.
- Chaque changement passe par une pull request et la CI avant intégration.
- En solo, l'auto-revue est indiquée clairement; elle ne compte pas comme revue croisée.

## Diapositive 4 — Vérifications avant revue

- Le changement répond à une exigence décrite dans le README.
- La logique de calcul reste indépendante de l'interface.
- Les messages indiquent comment corriger une entrée invalide.
- Les instructions de lancement et de tests sont à jour.

## Diapositive 5 — Checklist de revue

- Noms compréhensibles et fonctions courtes.
- Pas de calcul du discriminant dupliqué dans l'interface.
- Les cas positif, nul et négatif sont couverts.
- `a = 0` et les coefficients non entiers sont refusés.
- Les résultats et erreurs sont faciles à interpréter.

## Diapositive 6 — Cas mathématiques

- `x^2 - 3x + 2 = 0` : `Delta = 1`, racines `1` et `2`.
- `x^2 + 2x + 1 = 0` : `Delta = 0`, racine `-1`.
- `x^2 + 1 = 0` : `Delta = -4`, aucune racine réelle.
- `0x^2 + 2x + 1 = 0` : entrée refusée.

## Diapositive 7 — Commentaires constructifs

- Décrire le risque ou le comportement observé.
- Donner un exemple reproductible.
- Proposer une correction précise, sans jugement personnel.
- Exemple : « Pour `a = 0`, la formule divise par zéro. Peux-tu refuser ce coefficient à la saisie et ajouter un test ? »

## Diapositive 8 — CI GitHub Actions

- Déclencheurs : push vers `main` et pull request vers `main`.
- Étapes : récupérer le code, installer Python, vérifier la syntaxe, exécuter `unittest`.
- Une vérification rouge bloque l'intégration jusqu'à correction.

## Diapositive 9 — Résultats de la vérification

- Neuf tests couvrent les trois cas du discriminant, les entrées invalides et les réponses HTTP de l'interface.
- Exemple exécuté : `a = 1`, `b = -3`, `c = 2` donne `Delta = 1` et deux racines réelles.
- GitHub Actions construit le paquet puis exécute les tests à chaque push et pull request.

## Diapositive 10 — Bilan et limites

- Le découpage sépare interface, logique et tests.
- Le workflow automatise une vérification reproductible.
- L'auto-revue ne fournit pas le regard indépendant prévu par la consigne en binôme.
- Pour lever cette limite, demander à un autre étudiant d'examiner une pull request si cela devient possible.


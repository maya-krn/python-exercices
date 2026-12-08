# Exercices Python

Les 12 exercices du module *Python pour l'analyse de données*.

| Exercice | Sujet | Fichier |
|---|---|---|
| 01 | Variables et calculs | `exercice.py` |
| 02 | Conditions | `exercice.py` |
| 03 | Listes et boucles | `exercice.py` |
| 04 | Dictionnaires | `exercice.py` |
| 05 | Fonctions et modules | `outils.py` + `main.py` |
| 06 | Premier contact avec le Titanic | `exercice.ipynb` |
| 07 | Filtrer, trier, compter | `exercice.ipynb` |
| 08 | Nettoyer et justifier | `exercice.ipynb` |
| 09 | Agréger pour répondre à des questions | `exercice.ipynb` |
| 10 | Jointure | `exercice.ipynb` |
| 11 | Séries temporelles (taxis) | `exercice.ipynb` |
| 12 | Visualisations | `exercice.ipynb` |

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Lancer

- Exercices 01 à 05 : dans le dossier de l'exercice, `python exercice.py` (ou `python main.py` pour le 05).
- Exercices 06 à 12 : ouvrir le notebook, choisir le kernel `.venv`, puis **Restart** et **Run All**.

L'exercice 08 crée `data/titanic_propre.csv`, utilisé par les exercices 09 et 10.
Il faut donc lancer le 08 avant le 09 et le 10.

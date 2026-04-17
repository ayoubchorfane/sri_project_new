# SRI - Système de Recherche d'Information

## Structure
```
SRI_PROJECT/
├── documents/          ← corpus (fichiers .txt / .html)
├── indexation/
│   ├── extracteur.py
│   ├── preprocesseur.py
│   └── indexeur.py
├── modeles/
│   ├── booleen_classique.py
│   ├── booleen_etendu.py
│   ├── flou.py
│   └── vect.py
├── interface/
│   └── app.py          ← interface Tkinter
├── main.py
└── index.json          ← généré automatiquement
```

## Lancement

```bash
# Interface graphique (défaut)
python main.py

# Mode console
python main.py --cli

# Forcer la réindexation
python main.py --index
```

## Syntaxe des requêtes

| Modèle | Exemple |
|---|---|
| Booléen Classique | `python AND machine NOT réseau` |
| Booléen Étendu | `apprentissage OR données` |
| Flou | `NOT réseau AND python` |
| Vectoriel | `machine learning algorithme` |

## Dépendances
Python standard uniquement (math, os, re, json, tkinter).
"""
Modèle Flou (Fuzzy)
Opérateurs de Łukasiewicz :
  AND : max(0, a + b - 1)
  OR  : min(1, a + b)
  NOT : 1 - a
"""
from indexation.preprocesseur import pretraiter

def score_terme_flou(terme, doc, index_inverse):
    """Degré d'appartenance d'un terme à un document (0 à 1)."""
    termes_prep = pretraiter(terme.lower())
    if not termes_prep:
        return 0.0
    t = termes_prep[0]
    scores = index_inverse.get(t, {})
    if not scores:
        return 0.0
    score_doc = scores.get(doc, 0.0)
    max_score = max(scores.values())
    return score_doc / max_score if max_score > 0 else 0.0

def luk_and(a, b):
    return max(0.0, a + b - 1)

def luk_or(a, b):
    return min(1.0, a + b)

def luk_not(a):
    return 1.0 - a

def recherche_floue(requete, index_inverse, documents, seuil=0.1):
    """
    Requête: termes séparés par AND/OR, NOT devant un terme.
    Retourne: list of (doc, score) trié par score décroissant.
    """
    mots = requete.split()
    # Parser : liste de (negation: bool, terme: str, operateur_suivant: str)
    parsed = []
    i = 0
    while i < len(mots):
        neg = False
        if mots[i].upper() == 'NOT':
            neg = True
            i += 1
        if i < len(mots) and mots[i].upper() not in ('AND', 'OR', 'NOT'):
            terme = mots[i]
            op = 'OR'
            if i + 1 < len(mots) and mots[i+1].upper() in ('AND', 'OR'):
                op = mots[i+1].upper()
                i += 1
            parsed.append((neg, terme, op))
        i += 1
    
    if not parsed:
        return []
    
    resultats = []
    for doc in documents:
        scores = []
        for neg, terme, _ in parsed:
            s = score_terme_flou(terme, doc, index_inverse)
            if neg:
                s = luk_not(s)
            scores.append(s)
        
        # Combiner avec opérateurs
        score_final = scores[0]
        for idx, (neg, terme, op) in enumerate(parsed[:-1]):
            next_op = op
            if next_op == 'AND':
                score_final = luk_and(score_final, scores[idx+1])
            else:
                score_final = luk_or(score_final, scores[idx+1])
        
        if score_final > seuil:
            resultats.append((doc, round(score_final, 4)))
    
    return sorted(resultats, key=lambda x: x[1], reverse=True)
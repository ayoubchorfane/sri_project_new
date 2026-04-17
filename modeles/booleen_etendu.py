from indexation.preprocesseur import pretraiter
import math

def score_terme(terme, doc, index_inverse):
    termes_prep = pretraiter(terme.lower())
    if not termes_prep:
        return 0.0
    t = termes_prep[0]
    scores = index_inverse.get(t, {})
    if not scores:
        return 0.0
    score_doc = scores.get(doc, 0.0)
    max_score = max(scores.values()) if scores else 1.0
    return score_doc / max_score if max_score > 0 else 0.0

def recherche_booleenne_etendue(requete, index_inverse, documents, seuil=0.05):
    mots = requete.split()
    termes = []
    operateurs = []
    
    for mot in mots:
        if mot.upper() in ('AND', 'OR', 'NOT'):
            operateurs.append(mot.upper())
        else:
            termes.append(mot)
    
    if not termes:
        return []
    
    resultats = []
    for doc in documents:
        scores_termes = [score_terme(t, doc, index_inverse) for t in termes]
        
        if not operateurs:
            score_final = max(scores_termes) if scores_termes else 0.0
        else:
            op = operateurs[0] if operateurs else 'OR'
            if op == 'AND':
                score_final = math.sqrt(sum(s**2 for s in scores_termes) / len(scores_termes))
            else:
                score_final = 1 - math.sqrt(sum((1-s)**2 for s in scores_termes) / len(scores_termes))
        
        if score_final > seuil:
            resultats.append((doc, round(score_final, 4)))
    
    return sorted(resultats, key=lambda x: x[1], reverse=True)
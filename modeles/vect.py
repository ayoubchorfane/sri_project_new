"""
Modèle Vectoriel (TF-IDF + similarité cosinus)
"""
import math
from indexation.preprocesseur import pretraiter

def construire_vecteur_requete(requete, idf):
    """Construit le vecteur TF-IDF de la requête."""
    tokens = pretraiter(requete)
    freq = {}
    for t in tokens:
        freq[t] = freq.get(t, 0) + 1
    total = sum(freq.values()) or 1
    vecteur = {}
    for terme, count in freq.items():
        tf = count / total
        vecteur[terme] = tf * idf.get(terme, 0.1)
    return vecteur

def cosinus(vecteur_q, vecteur_doc):
    """Calcule la similarité cosinus entre deux vecteurs."""
    termes_communs = set(vecteur_q.keys()) & set(vecteur_doc.keys())
    if not termes_communs:
        return 0.0
    
    produit = sum(vecteur_q[t] * vecteur_doc[t] for t in termes_communs)
    
    norme_q = math.sqrt(sum(v**2 for v in vecteur_q.values()))
    norme_d = math.sqrt(sum(v**2 for v in vecteur_doc.values()))
    
    if norme_q == 0 or norme_d == 0:
        return 0.0
    return produit / (norme_q * norme_d)

def recherche_vectorielle(requete, index_inverse, tf_brut, idf, documents, seuil=0.01, top_k=10):
    """
    Recherche par similarité cosinus TF-IDF.
    Retourne: list of (doc, score) trié par score décroissant.
    """
    vecteur_q = construire_vecteur_requete(requete, idf)
    if not vecteur_q:
        return []
    
    # Construire vecteurs documents à partir de tf_brut et idf
    resultats = []
    for doc in documents:
        freq = tf_brut.get(doc, {})
        total = sum(freq.values()) or 1
        vecteur_doc = {}
        for terme, count in freq.items():
            tf = count / total
            vecteur_doc[terme] = tf * idf.get(terme, 0.1)
        
        score = cosinus(vecteur_q, vecteur_doc)
        if score > seuil:
            resultats.append((doc, round(score, 4)))
    
    resultats.sort(key=lambda x: x[1], reverse=True)
    return resultats[:top_k]
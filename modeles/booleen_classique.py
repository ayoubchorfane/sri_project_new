import re
from indexation.preprocesseur import pretraiter

def recherche_booleenne(requete, index_inverse, documents):

    tokens = requete.upper().split()
    
    def get_docs(terme):
        terme_preprocesse = pretraiter(terme.lower())
        if not terme_preprocesse:
            return set()
        t = terme_preprocesse[0]
        return set(index_inverse.get(t, {}).keys())

    all_docs = set(documents)
    resultat = None
    operateur = 'OR'
    negation = False
    i = 0
    
    mots = requete.split()
    i = 0
    while i < len(mots):
        mot = mots[i].upper()
        if mot == 'AND':
            operateur = 'AND'
        elif mot == 'OR':
            operateur = 'OR'
        elif mot == 'NOT':
            negation = True
        else:
            ensemble = get_docs(mot)
            if negation:
                ensemble = all_docs - ensemble
                negation = False
            
            if resultat is None:
                resultat = ensemble
            elif operateur == 'AND':
                resultat = resultat & ensemble
            elif operateur == 'OR':
                resultat = resultat | ensemble
            operateur = 'OR'  
        i += 1
    
    if resultat is None:
        return []
    
    return sorted(list(resultat))

def afficher_resultats(docs_trouves):
    if not docs_trouves:
        print("  Aucun document trouvé.")
    else:
        for d in docs_trouves:
            print(f"  ✓ {d}")
import os

DOSSIER_DOCUMENTS = os.path.join(os.path.dirname(__file__), '..', 'documents')

def lister_documents():
    dossier = os.path.abspath(DOSSIER_DOCUMENTS)
    if not os.path.exists(dossier):
        return []
    fichiers = []
    for f in os.listdir(dossier):
        chemin = os.path.join(dossier, f)
        if os.path.isfile(chemin):
            fichiers.append(chemin)
    return sorted(fichiers)

def lire_document(chemin):
    try:
        with open(chemin, 'r', encoding='utf-8', errors='ignore') as f:
            contenu = f.read()
        import re
        contenu = re.sub(r'<[^>]+>', ' ', contenu)
        contenu = re.sub(r'&[a-z]+;', ' ', contenu)
        return contenu
    except Exception as e:
        print(f"Erreur lecture {chemin}: {e}")
        return ""

def extraire_tous():
    docs = {}
    for chemin in lister_documents():
        nom = os.path.basename(chemin)
        docs[nom] = lire_document(chemin)
    return docs
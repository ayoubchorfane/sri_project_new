import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from indexation.indexeur import charger_index, construire_index
from modeles.booleen_classique import recherche_booleenne
from modeles.booleen_etendu import recherche_booleenne_etendue
from modeles.flou import recherche_floue
from modeles.vect import recherche_vectorielle


def mode_console(index_inverse, tf_brut, idf, documents):
    print("\n=== SRI - Mode Console ===")
    print("Modèles : 1=Booléen Classique  2=Booléen Étendu  3=Flou  4=Vectoriel")
    print("Tapez 'quit' pour quitter.\n")

    while True:
        requete = input("Requête > ").strip()
        if requete.lower() in ('quit', 'exit', 'q'):
            break
        if not requete:
            continue

        choix = input("Modèle [1/2/3/4] (défaut=4) > ").strip() or '4'

        print()
        if choix == '1':
            docs = recherche_booleenne(requete, index_inverse, documents)
            print(f"Booléen Classique — {len(docs)} résultat(s)")
            for d in docs:
                print(f"  ✓ {d}")
        elif choix == '2':
            res = recherche_booleenne_etendue(requete, index_inverse, documents)
            print(f"Booléen Étendu — {len(res)} résultat(s)")
            for doc, score in res:
                print(f"  {score:.4f}  {doc}")
        elif choix == '3':
            res = recherche_floue(requete, index_inverse, documents)
            print(f"Flou — {len(res)} résultat(s)")
            for doc, score in res:
                print(f"  {score:.4f}  {doc}")
        else:
            res = recherche_vectorielle(requete, index_inverse, tf_brut, idf, documents)
            print(f"Vectoriel — {len(res)} résultat(s)")
            for doc, score in res:
                print(f"  {score:.4f}  {doc}")
        print()


def main():
    args = sys.argv[1:]

    if '--index' in args:
        print("[main] Réindexation en cours...")
        idx_path = os.path.join(os.path.dirname(__file__), 'index.json')
        if os.path.exists(idx_path):
            os.remove(idx_path)
        construire_index()
        print("[main] Indexation terminée.")
        return
    
    print("[main] Chargement de l'index...")
    index_inverse, tf_brut, idf, documents = charger_index()
    print(f"[main] {len(documents)} documents, {len(index_inverse)} termes.\n")

    if '--cli' in args:
        mode_console(index_inverse, tf_brut, idf, documents)
    else:
        
        from interface.app import AppSRI
        app = AppSRI()
        app.mainloop()


if __name__ == '__main__':
    main()

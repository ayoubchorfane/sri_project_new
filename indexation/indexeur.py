import math
import json
import os
from indexation.extracteur import extraire_tous
from indexation.preprocesseur import pretraiter

INDEX_PATH = os.path.join(os.path.dirname(__file__), '..', 'index.json')

def construire_index():
    corpus = extraire_tous()
    documents = list(corpus.keys())
    N = len(documents)
    tf_brut = {}
    for doc, texte in corpus.items():
        tokens = pretraiter(texte)
        freq = {}
        for t in tokens:
            freq[t] = freq.get(t, 0) + 1
        tf_brut[doc] = freq
    df = {}
    for doc, freq in tf_brut.items():
        for terme in freq:
            df[terme] = df.get(terme, 0) + 1

    idf = {}
    for terme, n in df.items():
        idf[terme] = math.log((N + 1) / (n + 1)) + 1 
    index_inverse = {}
    tfidf = {}
    for doc, freq in tf_brut.items():
        total = sum(freq.values()) or 1
        vecteur = {}
        for terme, count in freq.items():
            tf = count / total
            score = tf * idf.get(terme, 1)
            vecteur[terme] = score
            if terme not in index_inverse:
                index_inverse[terme] = {}
            index_inverse[terme][doc] = score
        tfidf[doc] = vecteur
    data = {
        'index_inverse': index_inverse,
        'tf_brut': tf_brut,
        'idf': idf,
        'documents': documents
    }
    with open(INDEX_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"[Indexeur] {N} documents indexés, {len(index_inverse)} termes uniques.")
    return index_inverse, tf_brut, idf, documents

def charger_index():
    if os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data['index_inverse'], data['tf_brut'], data['idf'], data['documents']
    return construire_index()
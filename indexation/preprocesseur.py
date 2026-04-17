import re
import string

STOPWORDS_FR = {
    "le", "la", "les", "un", "une", "des", "de", "du", "et", "en", "à",
    "au", "aux", "ce", "se", "sa", "son", "ses", "mon", "ma", "mes",
    "ton", "ta", "tes", "nous", "vous", "ils", "elles", "je", "tu", "il",
    "elle", "on", "que", "qui", "quoi", "dont", "où", "ou", "mais", "car",
    "donc", "or", "ni", "ne", "pas", "plus", "très", "bien", "avec",
    "pour", "par", "sur", "sous", "dans", "entre", "vers", "chez", "est",
    "sont", "être", "avoir", "été", "fait", "faire", "this", "the", "is",
    "of", "and", "in", "to", "a", "that", "for", "it", "with", "as",
    "was", "are", "be", "has", "an", "by", "from", "at", "or", "have"
}

def tokeniser(texte):
    texte = texte.lower()
    texte = re.sub(r'[^a-zàâçéèêëîïôûùüÿñæœ\s]', ' ', texte)
    tokens = texte.split()
    return tokens

def supprimer_stopwords(tokens):
    return [t for t in tokens if t not in STOPWORDS_FR and len(t) > 2]

def stemmer_simple(mot):
    suffixes = ['ation', 'tions', 'ment', 'ments', 'ique', 'iques',
                'isme', 'iste', 'istes', 'ing', 'tion', 'sion', 'eur',
                'eurs', 'ité', 'ités', 'age', 'ages', 'ance', 'ances']
    for suf in sorted(suffixes, key=len, reverse=True):
        if mot.endswith(suf) and len(mot) - len(suf) >= 3:
            return mot[:-len(suf)]
    if mot.endswith('ux') and len(mot) > 3:
        return mot[:-2] + 'al'
    if mot.endswith('s') and len(mot) > 3:
        return mot[:-1]
    return mot

def pretraiter(texte, avec_stemming=True):
    """Pipeline complet de prétraitement."""
    tokens = tokeniser(texte)
    tokens = supprimer_stopwords(tokens)
    if avec_stemming:
        tokens = [stemmer_simple(t) for t in tokens]
    return tokens
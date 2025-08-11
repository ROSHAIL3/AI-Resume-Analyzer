import spacy
from collections import Counter
import math
import re
# load lazily
_nlp = None

def _get_nlp():
    global _nlp
    if _nlp is None:
        _nlp = spacy.load("en_core_web_sm")
    return _nlp

def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text)
    text = text.replace("\r", " ").replace("\n", " ")
    return text.strip()

def extract_keywords_spacy(text: str, top_n: int = 25):
    """
    Extract keywords using spaCy noun_chunks + entities + frequent tokens.
    Returns list of (keyword, count) sorted desc.
    """
    nlp = _get_nlp()
    text = clean_text(text)
    doc = nlp(text)
    candidates = []
    for chunk in doc.noun_chunks:
        token = chunk.text.lower().strip()
        if len(token) > 1:
            candidates.append(token)
    for ent in doc.ents:
        token = ent.text.lower().strip()
        if len(token) > 1:
            candidates.append(token)
    # also top verbs/nouns single tokens
    for token in doc:
        if not token.is_stop and token.is_alpha and len(token.text) > 2:
            if token.pos_ in ("NOUN", "PROPN", "VERB", "ADJ"):
                candidates.append(token.lemma_.lower())
    counts = Counter(candidates)
    most = counts.most_common(top_n)
    return most

def get_readability_score(text: str) -> float:
    """
    A simple Flesch reading ease implementation.
    """
    # simple heuristics
    sents = re.split(r'[.!?]+', text)
    sents = [s.strip() for s in sents if s.strip()]
    words = re.findall(r'\w+', text)
    num_sent = max(1, len(sents))
    num_words = max(1, len(words))
    # estimate syllables crudely: number of vowel groups per word
    def syllables(word):
        word = word.lower()
        groups = re.findall(r'[aeiouy]+', word)
        return max(1, len(groups))
    syll = sum(syllables(w) for w in words)
    # Flesch Reading Ease
    asl = num_words / num_sent
    asw = syll / num_words
    flesch = 206.835 - 1.015 * asl - 84.6 * asw
    return flesch

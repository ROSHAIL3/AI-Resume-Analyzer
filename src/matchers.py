from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import Tuple, Dict, List

def _prepare_texts(*texts):
    return [t if t is not None else "" for t in texts]

def score_resume_vs_jd(resume_text: str, jd_text: str) -> Tuple[float, Dict]:
    """
    Returns (score_float_between_0_and_1, detail dict)
    Uses TF-IDF over resume and JD and computes cosine similarity.
    Also outputs top contributing terms.
    """
    a, b = _prepare_texts(resume_text, jd_text)
    vect = TfidfVectorizer(stop_words="english", ngram_range=(1,2), max_features=5000)
    X = vect.fit_transform([a, b])
    sim = float(cosine_similarity(X[0:1], X[1:2])[0,0])
    # compute term importance difference
    resume_vec = X[0].toarray().ravel()
    jd_vec = X[1].toarray().ravel()
    feature_names = vect.get_feature_names_out()
    diffs = (jd_vec - resume_vec)
    # top features helpful for JD but low in resume
    top_idx = diffs.argsort()[::-1][:15]
    top_features = [(feature_names[i], float(diffs[i])) for i in top_idx if diffs[i] > 0]
    detail = {
        "cosine_similarity": sim,
        "top_jd_terms_missing": top_features[:10]
    }
    return sim, detail

def top_missing_skills(jd_kws: List[tuple], resume_kws: List[tuple], n=8) -> List[str]:
    """
    jd_kws and resume_kws are lists like [(kw, count), ...]
    Returns list of JD keywords not in resume top keywords.
    """
    resume_set = set([kw for kw, _ in resume_kws])
    missing = [kw for kw, _ in jd_kws if kw not in resume_set]
    return missing[:n]

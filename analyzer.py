"""
ANALYSER FOR RESUME
"""
# ================================ CONFIG IMPORTS ================================
import re
from collections import Counter
from config import (ALL_SKILLS, SKILL_PHRASES, SKILL_ALIASES)
# ================================ TOKENISE FUNCTION ================================

def _tokenise(data:str) -> list:

    data = data.lower()
    # line breaks -> spaces, so a phrase wrapped across lines still matches
    data = re.sub(r"\s+", " ", data)
    # power bi -> powerbi
    sorted_phrases = sorted(SKILL_PHRASES, key=len, reverse=True)
    for phrase in sorted_phrases:
        data = data.replace(phrase,SKILL_PHRASES[phrase])
    # split
    all_keywords = re.split(r"[^a-z0-9+#]+", data)
    # aliases
    cleaned_keywords = [SKILL_ALIASES.get(kw,kw) for kw in all_keywords if kw]

    return cleaned_keywords

# ================================ COUNT KEYWORDS FUNCTION ================================

def count_keywords(data:str) -> Counter:

    tokens = _tokenise(data)
    keywords = [t for t in tokens if t in ALL_SKILLS]
    skill_count = Counter(keywords)

    return skill_count

# ================================ SCORE FUNCTION ================================

def score(jd_cnt:Counter, resume_cnt:Counter) -> float:
    if len(jd_cnt)==0:
        return 0.0

    matched = jd_cnt.keys() & resume_cnt.keys()
    result = (len(matched)/len(jd_cnt))*100

    return result

# ================================ WEIGHTED SCORE FUNCTION ================================

def weighted_score(jd_cnt:Counter, resume_cnt:Counter) -> float:
    if len(jd_cnt)==0:
        return 0.0

    matched = jd_cnt.keys() & resume_cnt.keys()
    weighted_sum = 0
    for kw in matched:
        weighted_sum += jd_cnt.get(kw,0)

    result = (weighted_sum/sum(jd_cnt.values())) * 100

    return result

# ================================ MISSING FUNCTION ================================

def missed_matched_keywords(jd_cnt:Counter, resume_cnt:Counter) -> tuple:
    # JD and Resume Intersection -> Then JD - matched
    matched = jd_cnt.keys() & resume_cnt.keys()
    missed = jd_cnt.keys() - matched
    key = lambda x: (-jd_cnt.get(x,0), x)
    return sorted(missed, key=key), sorted(matched, key=key)

# =======================================================================================
# TEST

if __name__ == "__main__":

    a = "role dashboards involve... power bi postgres.. psql.. java.. data ingestion hello, (hi) a - an yeah c++ c# .NET NET. .NET."
    print(count_keywords(a))
    print(count_keywords("A/B\nTesting and Power\nBI"))   # wrapped phrases

    jd = Counter({"airflow": 3, "docker": 1, "python": 1})
    resume = Counter({"python": 2, "sql": 1})
    print(score(jd, resume), weighted_score(jd, resume), missed_matched_keywords(jd, resume))
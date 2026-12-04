"""Small dependency-free reference scoring utilities; not a full ASD model."""
import math

def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("nonempty vectors of equal length required")
    if not all(math.isfinite(v) for v in (*a, *b)):
        raise ValueError("nonfinite embedding")
    na, nb = math.sqrt(sum(v*v for v in a)), math.sqrt(sum(v*v for v in b))
    if na == 0 or nb == 0:
        raise ValueError("zero norm embedding")
    return max(-1.0, min(1.0, sum(x*y for x,y in zip(a,b))/(na*nb)))

def audio_score(query, support):
    if not support:
        raise ValueError("audio memory requires at least one normal support")
    return 1.0 - max(cosine(query, v) for v in support)

def text_margin(query, normal, anomaly):
    return cosine(query, anomaly) - cosine(query, normal)

def standardize(score, center, scale):
    # center and scale must be fitted on independent development data, not test.
    if not all(math.isfinite(v) for v in (score, center, scale)) or scale <= 0:
        raise ValueError("finite values and positive independent scale required")
    return (score-center)/scale

def fuse(audio, text, weight):
    if not all(math.isfinite(v) for v in (audio, text, weight)) or not 0 <= weight <= 1:
        raise ValueError("finite scores and weight in [0,1] required")
    return (1-weight)*audio + weight*text

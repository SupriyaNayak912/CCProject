from typing import Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def evaluate_answer(model_answer: str, student_answer: str, max_marks: int) -> Tuple[float, float]:
    """
    Returns (ai_score, plagiarism_percent).
    - ai_score: scaled similarity * max_marks
    - plagiarism_percent: similarity * 100
    """
    texts = [model_answer or "", student_answer or ""]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform(texts)
    sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    sim = float(max(0.0, min(1.0, sim)))
    ai_score = round(sim * float(max_marks), 2)
    plagiarism_percent = round(sim * 100.0, 2)
    return ai_score, plagiarism_percent



"""
NLP Engine: keyword extraction, TF-IDF matching, frequency analysis.
Uses spaCy for NLP and scikit-learn for vectorization.
"""
import re
from collections import Counter
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load spaCy model once at module level (expensive to reload)
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    raise RuntimeError(
        "spaCy model not found. Run: python -m spacy download en_core_web_sm"
    )


def extract_keywords(text: str, top_n: int = 30) -> list[str]:
    """
    Extract the most meaningful keywords from text.
    
    Strategy:
    1. Parse with spaCy to get POS tags
    2. Keep only nouns, proper nouns, verbs (content words)
    3. Remove stopwords and very short tokens
    4. Return top N by frequency
    """
    doc = nlp(text.lower())
    
    # Keep meaningful POS tags only
    keywords = [
        token.lemma_
        for token in doc
        if token.pos_ in ('NOUN', 'PROPN', 'VERB')
        and not token.is_stop
        and not token.is_punct
        and len(token.text) > 2
        and token.text.isalpha()
    ]
    
    # Also extract noun phrases (e.g. "machine learning", "rest api")
    noun_phrases = [
        chunk.text.lower()
        for chunk in doc.noun_chunks
        if len(chunk.text.split()) > 1  # multi-word only
    ]
    
    # Count and return most frequent
    counter = Counter(keywords + noun_phrases)
    return [word for word, _ in counter.most_common(top_n)]


def compute_tfidf_similarity(resume_text: str, jd_text: str) -> float:
    """
    Compute TF-IDF cosine similarity between resume and job description.
    
    TF-IDF weights terms by how important they are in this document
    vs. how common they are overall — gives better results than
    simple word overlap.
    
    Returns: float between 0.0 and 1.0
    """
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),   # captures "machine learning", "rest api" etc.
        max_features=5000,
    )
    
    # Fit on both documents together so vocabulary is shared
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
    
    # Cosine similarity between the two document vectors
    similarity = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])
    return round(float(similarity[0][0]), 4)


def find_keyword_matches(resume_text: str, jd_text: str) -> dict:
    """
    Compare keywords in resume vs job description.
    Returns lists of matched and missing keywords.
    """
    resume_kws = set(extract_keywords(resume_text, top_n=50))
    jd_kws = set(extract_keywords(jd_text, top_n=50))
    
    # Also do exact phrase matching for technical terms
    # (spaCy sometimes misses hyphenated terms like "CI/CD")
    jd_words = set(re.findall(r'\b[A-Za-z][A-Za-z0-9\-\+\.\/]{2,}\b', jd_text))
    jd_words = {w.lower() for w in jd_words if len(w) > 2}
    resume_lower = resume_text.lower()
    
    exact_matches = {w for w in jd_words if w in resume_lower}
    exact_missing = jd_words - exact_matches
    
    # Combine semantic + exact matching results
    matched = list(resume_kws & jd_kws | exact_matches)[:25]
    missing = list((jd_kws - resume_kws) | exact_missing)[:20]
    
    match_pct = len(matched) / max(len(jd_kws), 1) * 100
    
    return {
        'matched': matched,
        'missing': missing,
        'match_percentage': round(min(match_pct, 100), 1),
    }
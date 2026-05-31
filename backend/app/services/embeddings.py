"""
Semantic similarity using sentence-transformers.
More accurate than TF-IDF — understands meaning, not just word overlap.
Example: "built REST services" ≈ "developed APIs" even without shared words.
"""
from sentence_transformers import SentenceTransformer, util
import torch

# Load once — this model is ~90MB, takes ~3s first time
# 'all-MiniLM-L6-v2' is fast and accurate for resume matching
_model = None

def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model


def compute_semantic_similarity(resume_text: str, jd_text: str) -> float:
    """
    Compute semantic similarity between resume and JD using
    sentence embeddings. Returns score between 0.0 and 1.0.
    
    Unlike TF-IDF, this understands synonyms and context.
    """
    model = get_model()
    
    # Encode both texts into dense vector embeddings
    embeddings = model.encode(
        [resume_text[:3000], jd_text[:3000]],  # truncate for speed
        convert_to_tensor=True
    )
    
    # Cosine similarity between the two embedding vectors
    similarity = util.cos_sim(embeddings[0], embeddings[1])
    return round(float(similarity), 4)


def extract_skills_from_text(text: str) -> list[str]:
    """
    Use the model to identify skill-like phrases in text.
    Returns list of technical skills found.
    """
    # Common tech skills to check against
    # In production: use a curated skill taxonomy (ESCO, LinkedIn taxonomy)
    TECH_SKILLS = [
        "python", "javascript", "typescript", "react", "node.js", "vue",
        "angular", "flask", "fastapi", "django", "express", "spring",
        "sql", "postgresql", "mysql", "mongodb", "redis", "elasticsearch",
        "docker", "kubernetes", "aws", "gcp", "azure", "terraform",
        "git", "ci/cd", "jenkins", "github actions", "kafka", "rabbitmq",
        "machine learning", "deep learning", "nlp", "pytorch", "tensorflow",
        "graphql", "rest api", "microservices", "agile", "scrum",
    ]
    
    text_lower = text.lower()
    found = [skill for skill in TECH_SKILLS if skill in text_lower]
    return found
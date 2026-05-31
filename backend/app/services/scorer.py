"""
Section scorer: evaluates each resume section independently.
Each section has its own rubric based on recruiter best practices.
"""
import re


def score_contact_section(text: str) -> dict:
    """Check for essential contact info: email, phone, LinkedIn, location."""
    checks = {
        'email':    bool(re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)),
        'phone':    bool(re.search(r'[\+]?[\d\s\-\(\)]{10,}', text)),
        'linkedin': bool(re.search(r'linkedin\.com', text, re.I)),
        'github':   bool(re.search(r'github\.com', text, re.I)),
        'location': bool(re.search(r'\b[A-Z][a-z]+,?\s+[A-Z]{2}\b', text)),
    }
    # Weight: email + phone are critical (40 pts), rest are bonuses
    score = sum([
        checks['email']    * 35,
        checks['phone']    * 30,
        checks['linkedin'] * 20,
        checks['github']   * 10,
        checks['location'] * 5,
    ])
    return {'score': min(score, 100), 'details': checks}


def score_experience_section(text: str) -> dict:
    """
    Score experience section on:
    - Has quantified achievements (numbers, percentages)
    - Uses action verbs
    - Has date ranges
    - Adequate length
    """
    has_numbers = bool(re.search(r'\d+%|\$\d+|\d+x|\d+\s*(users|clients|systems)', text, re.I))
    has_dates   = bool(re.search(r'20\d\d\s*[-–]\s*(20\d\d|present)', text, re.I))
    
    # Action verb check — strong resume language
    action_verbs = ['led', 'built', 'developed', 'architected', 'reduced',
                    'increased', 'managed', 'launched', 'optimized', 'designed']
    has_action_verbs = any(verb in text.lower() for verb in action_verbs)
    
    word_count = len(text.split())
    adequate_length = word_count >= 100  # at least 100 words of experience
    
    score = sum([
        has_numbers     * 30,
        has_dates       * 25,
        has_action_verbs * 25,
        adequate_length  * 20,
    ])
    return {'score': score, 'has_numbers': has_numbers, 'has_dates': has_dates}


def score_skills_section(resume_skills: list, jd_skills: list) -> dict:
    """Score skills section based on overlap with job requirements."""
    if not jd_skills:
        return {'score': 50, 'match_count': 0}
    
    resume_lower = {s.lower() for s in resume_skills}
    jd_lower     = {s.lower() for s in jd_skills}
    
    matched = resume_lower & jd_lower
    match_pct = len(matched) / len(jd_lower) * 100
    
    return {
        'score': round(match_pct),
        'match_count': len(matched),
        'total_required': len(jd_lower),
    }


def compute_section_scores(sections: dict, jd_text: str) -> dict:
    """
    Run all section scorers and return a unified scoring report.
    
    sections: output of parser.detect_sections()
    jd_text: raw job description text
    """
    from .nlp_engine import extract_keywords
    
    jd_keywords = extract_keywords(jd_text)
    
    return {
        'contact':    score_contact_section(sections.get('contact', '')),
        'summary':    {'score': 70 if len(sections.get('summary', '').split()) > 30 else 40},
        'experience': score_experience_section(sections.get('experience', '')),
        'education':  {'score': 85 if sections.get('education') else 0},
        'skills':     score_skills_section(
                          extract_keywords(sections.get('skills', '')),
                          jd_keywords
                      ),
    }
"""
/api/analyze endpoint
Orchestrates the full resume evaluation pipeline.
"""
import os
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from app.services.parser import extract_text_from_pdf, extract_text_from_docx, detect_sections
from app.services.nlp_engine import find_keyword_matches, compute_tfidf_similarity
from app.services.embeddings import compute_semantic_similarity, extract_skills_from_text
from app.services.scorer import compute_section_scores
from app.services.suggestions import generate_suggestions

analyze_bp = Blueprint('analyze', __name__)

ALLOWED_EXTENSIONS = {'pdf', 'docx'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB


def allowed_file(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@analyze_bp.route('/analyze', methods=['POST'])
def analyze_resume():
    """
    POST /api/analyze
    
    Form data:
      - resume: File (PDF or DOCX)
      - job_description: str
      
    Returns: JSON with full analysis results
    """
    # --- Validation ---
    if 'resume' not in request.files:
        return jsonify({'error': 'No resume file provided'}), 400
    
    file = request.files['resume']
    job_description = request.form.get('job_description', '').strip()
    
    if not file.filename:
        return jsonify({'error': 'Empty file name'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Only PDF and DOCX files are supported'}), 400
    
    if not job_description:
        return jsonify({'error': 'Job description is required'}), 400
    
    # --- Parse Resume ---
    file_bytes = file.read()
    
    if len(file_bytes) > MAX_FILE_SIZE:
        return jsonify({'error': 'File too large (max 5MB)'}), 400
    
    ext = file.filename.rsplit('.', 1)[1].lower()
    
    try:
        resume_text = (
            extract_text_from_pdf(file_bytes)  if ext == 'pdf'
            else extract_text_from_docx(file_bytes)
        )
    except Exception as e:
        return jsonify({'error': f'Failed to parse file: {str(e)}'}), 422
    
    if len(resume_text.strip()) < 100:
        return jsonify({'error': 'Resume appears to be empty or unreadable'}), 422
    
    # --- Run Analysis Pipeline ---
    sections = detect_sections(resume_text)
    
    # 1. Keyword matching
    keyword_result = find_keyword_matches(resume_text, job_description)
    
    # 2. TF-IDF similarity (fast)
    tfidf_score = compute_tfidf_similarity(resume_text, job_description)
    
    # 3. Semantic similarity (more accurate, slower)
    semantic_score = compute_semantic_similarity(resume_text, job_description)
    
    # 4. Skills extraction
    resume_skills = extract_skills_from_text(resume_text)
    jd_skills     = extract_skills_from_text(job_description)
    skills_overlap = len(set(resume_skills) & set(jd_skills))
    skills_pct     = round(skills_overlap / max(len(jd_skills), 1) * 100)
    
    # 5. Section scoring
    section_scores = compute_section_scores(sections, job_description)
    
    # 6. Compute composite ATS score
    # Weighted average: semantic similarity carries most weight
    ats_score = round(
        (semantic_score * 40) +     # semantic meaning match
        (tfidf_score    * 25) +     # keyword frequency match
        (keyword_result['match_percentage'] / 100 * 25) +  # keyword overlap
        (skills_pct / 100 * 10)    # skills match
    )
    ats_score = max(0, min(100, ats_score))
    
    # 7. Generate improvement suggestions
    suggestions = generate_suggestions(
        sections, keyword_result['missing'], skills_pct, ats_score
    )
    
    # --- Build Response ---
    return jsonify({
        'ats_score': ats_score,
        'tfidf_similarity': tfidf_score,
        'semantic_similarity': semantic_score,
        'keyword_analysis': {
            'matched':          keyword_result['matched'],
            'missing':          keyword_result['missing'],
            'match_percentage': keyword_result['match_percentage'],
        },
        'skills_analysis': {
            'resume_skills': resume_skills,
            'jd_skills':     jd_skills,
            'match_percentage': skills_pct,
        },
        'section_scores': {
            section: data['score']
            for section, data in section_scores.items()
        },
        'suggestions': suggestions,
        'word_count': len(resume_text.split()),
    })
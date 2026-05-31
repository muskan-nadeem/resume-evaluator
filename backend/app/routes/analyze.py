from flask import Blueprint, request, jsonify
from app.services.parser import extract_text_from_pdf, extract_text_from_docx, detect_sections
from app.services.nlp_engine import find_keyword_matches, compute_tfidf_similarity
from app.services.embeddings import compute_semantic_similarity, extract_skills_from_text
from app.services.scorer import compute_section_scores
from app.services.suggestions import generate_suggestions

analyze_bp = Blueprint('analyze', __name__)

ALLOWED_EXTENSIONS = {'pdf', 'docx'}
MAX_FILE_SIZE = 5 * 1024 * 1024


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@analyze_bp.route('/analyze', methods=['POST'])
def analyze_resume():
    if 'resume' not in request.files:
        return jsonify({'error': 'No resume file provided'}), 400

    file = request.files['resume']
    job_description = request.form.get('job_description', '').strip()

    if not file.filename:
        return jsonify({'error': 'Empty filename'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Only PDF and DOCX allowed'}), 400

    if not job_description:
        return jsonify({'error': 'Job description required'}), 400

    file_bytes = file.read()

    if len(file_bytes) > MAX_FILE_SIZE:
        return jsonify({'error': 'File too large'}), 400

    ext = file.filename.rsplit('.', 1)[1].lower()

    try:
        resume_text = (
            extract_text_from_pdf(file_bytes) if ext == 'pdf'
            else extract_text_from_docx(file_bytes)
        )
    except Exception as e:
        return jsonify({'error': f'Failed to parse file: {str(e)}'}), 422

    if len(resume_text.strip()) < 50:
        return jsonify({'error': 'Resume appears empty'}), 422

    # Run analysis pipeline
    sections        = detect_sections(resume_text)
    keyword_result  = find_keyword_matches(resume_text, job_description)
    tfidf_score     = compute_tfidf_similarity(resume_text, job_description)
    semantic_score  = compute_semantic_similarity(resume_text, job_description)
    resume_skills   = extract_skills_from_text(resume_text)
    jd_skills       = extract_skills_from_text(job_description)
    skills_pct      = round(len(set(resume_skills) & set(jd_skills)) / max(len(jd_skills), 1) * 100)
    section_scores  = compute_section_scores(sections, job_description)

    ats_score = round(
        (semantic_score * 40) +
        (tfidf_score    * 25) +
        (keyword_result['match_percentage'] / 100 * 25) +
        (skills_pct / 100 * 10)
    )
    ats_score = max(0, min(100, ats_score))

    suggestions = generate_suggestions(sections, keyword_result['missing'], skills_pct, ats_score)

    return jsonify({
        'ats_score':          ats_score,
        'tfidf_similarity':   tfidf_score,
        'semantic_similarity': semantic_score,
        'keyword_analysis': {
            'matched':          keyword_result['matched'],
            'missing':          keyword_result['missing'],
            'match_percentage': keyword_result['match_percentage'],
        },
        'skills_analysis': {
            'resume_skills':    resume_skills,
            'jd_skills':        jd_skills,
            'match_percentage': skills_pct,
        },
        'section_scores': {
            section: data['score']
            for section, data in section_scores.items()
        },
        'suggestions': suggestions,
        'word_count':   len(resume_text.split()),
    })
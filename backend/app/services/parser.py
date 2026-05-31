import io
import re

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Try multiple PDF extraction methods."""
    
    # Method 1: pdfminer
    try:
        from pdfminer.high_level import extract_text_to_fp
        from pdfminer.layout import LAParams
        output = io.StringIO()
        extract_text_to_fp(
            io.BytesIO(file_bytes),
            output,
            laparams=LAParams(),
            output_type='text',
            codec='utf-8'
        )
        text = output.getvalue().strip()
        if len(text) > 50:
            return text
    except Exception:
        pass

    # Method 2: pypdf
    try:
        import pypdf
        reader = pypdf.PdfReader(io.BytesIO(file_bytes))
        text = ''
        for page in reader.pages:
            text += page.extract_text() or ''
        if len(text.strip()) > 50:
            return text.strip()
    except Exception:
        pass

    raise ValueError(
        "Could not extract text from PDF. "
        "Please save as DOCX or use a text-based PDF."
    )


def extract_text_from_docx(file_bytes: bytes) -> str:
    from docx import Document
    doc = Document(io.BytesIO(file_bytes))
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    return '\n'.join(paragraphs)


def detect_sections(text: str) -> dict:
    section_patterns = {
        'contact':        r'(?i)(contact|personal\s+info|about\s+me)',
        'summary':        r'(?i)(summary|objective|profile|about)',
        'experience':     r'(?i)(experience|work\s+history|employment)',
        'education':      r'(?i)(education|academic|qualification)',
        'skills':         r'(?i)(skills|technologies|competencies)',
        'projects':       r'(?i)(projects|portfolio)',
        'certifications': r'(?i)(certif|award|achievement)',
    }

    sections = {key: '' for key in section_patterns}
    lines = text.split('\n')
    current_section = 'contact'

    for line in lines:
        line = line.strip()
        if not line:
            continue
        matched = False
        for section_name, pattern in section_patterns.items():
            if re.search(pattern, line) and len(line.split()) < 6:
                current_section = section_name
                matched = True
                break
        if not matched:
            sections[current_section] += line + ' '

    return sections
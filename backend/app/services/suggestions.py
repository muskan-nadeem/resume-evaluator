def generate_suggestions(sections: dict, missing_keywords: list, 
                          skills_pct: int, ats_score: int) -> list:
    suggestions = []

    # Check experience section
    exp = sections.get('experience', '')
    if not any(char.isdigit() for char in exp):
        suggestions.append({
            'priority': 'high',
            'message': 'Add numbers and percentages to your experience. Example: "Increased sales by 40%" instead of "Increased sales".'
        })

    # Check missing keywords
    if missing_keywords:
        top_missing = ', '.join(missing_keywords[:5])
        suggestions.append({
            'priority': 'high',
            'message': f'Add these missing keywords to your resume: {top_missing}'
        })

    # Check skills match
    if skills_pct < 60:
        suggestions.append({
            'priority': 'medium',
            'message': 'Your skills section needs more keywords from the job description.'
        })

    # Check summary
    summary = sections.get('summary', '')
    if len(summary.split()) < 30:
        suggestions.append({
            'priority': 'medium',
            'message': 'Write a stronger summary of 4-5 lines matching the job requirements.'
        })

    # Check LinkedIn
    contact = sections.get('contact', '')
    if 'linkedin' not in contact.lower():
        suggestions.append({
            'priority': 'medium',
            'message': 'Add your LinkedIn profile URL to the contact section.'
        })

    # ATS score based tip
    if ats_score < 70:
        suggestions.append({
            'priority': 'high',
            'message': 'Your ATS score is low. Mirror the exact keywords from the job description in your resume.'
        })
    else:
        suggestions.append({
            'priority': 'low',
            'message': 'Good score! Consider adding a Projects section to stand out further.'
        })

    return suggestions
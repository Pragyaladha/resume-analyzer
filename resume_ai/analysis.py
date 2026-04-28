"""
Resume analysis utility functions
"""

SKILLS_DICT = {
    'Data Scientist': [
        'python', 'sql', 'pandas', 'numpy', 'scikit-learn', 'tensorflow',
        'keras', 'machine learning', 'deep learning', 'statistics', 'analytics',
        'data analysis', 'visualization', 'matplotlib', 'seaborn', 'pytorch',
        'spark', 'hadoop', 'big data', 'regression', 'classification',
        'data mining', 'tableau', 'power bi', 'excel'
    ],
    'Web Developer': [
        'html', 'css', 'javascript', 'react', 'vue', 'angular', 'nodejs',
        'django', 'flask', 'fastapi', 'python', 'java', 'spring', 'mysql',
        'postgresql', 'mongodb', 'rest api', 'git', 'docker', 'kubernetes',
        'aws', 'gcp', 'azure', 'webpack', 'npm', 'typescript', 'sass', 'bootstrap'
    ],
    'AI Engineer': [
        'python', 'machine learning', 'deep learning', 'neural networks',
        'tensorflow', 'pytorch', 'keras', 'nlp', 'computer vision', 'opencv',
        'transformers', 'huggingface', 'llm', 'langchain', 'reinforcement learning',
        'data preprocessing', 'scikit-learn', 'pandas', 'numpy', 'cuda',
        'gpu', 'aws', 'gcp', 'azure', 'docker', 'mlops', 'model deployment'
    ]
}


def analyze_resume(text, job_role):
    """
    Analyze resume text against a specific job role.
    
    Args:
        text (str): Extracted resume text
        job_role (str): Target job role
    
    Returns:
        tuple: (score, matched_skills, missing_skills)
    """
    # Validate job role
    if job_role not in SKILLS_DICT:
        return 0, [], list(SKILLS_DICT[job_role])
    
    # Convert text to lowercase for matching
    text_lower = text.lower()
    
    # Get required skills for the job role
    required_skills = SKILLS_DICT[job_role]
    
    # Find matched skills
    matched_skills = []
    for skill in required_skills:
        if skill in text_lower:
            matched_skills.append(skill)
    
    # Find missing skills
    missing_skills = [skill for skill in required_skills if skill not in matched_skills]
    
    # Calculate score out of 100
    matched_count = len(matched_skills)
    total_skills = len(required_skills)
    score = int((matched_count / total_skills) * 100) if total_skills > 0 else 0
    
    return score, matched_skills, missing_skills

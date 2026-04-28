import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_resume_with_gemini(resume_text):

    prompt = f"""
    You are an expert ATS Resume Analyzer.

    Analyze the following resume:

    {resume_text}

    Provide:

    1. Overall Resume Score out of 100
    2. Strengths
    3. Weaknesses
    4. Missing Skills
    5. Suggested Improvements
    6. Suitable Job Roles

    Format clearly with headings.
    """

    response = model.generate_content(prompt)
    print("Gemini AI Response:", response)

    return response.text
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found")

client = Groq(api_key=GROQ_API_KEY)


def analyze_and_improve_resume(resume_text, job_description, mode,template):
    resume_text = resume_text[:4000]
    job_description = job_description[:2000]

    # Mode-specific instructions
    if mode == "internship":
        mode_instruction = """
The candidate is a STUDENT or FRESHER applying for an INTERNSHIP.
Focus on:
- Projects
- Skills
- Coursework
- Learning ability
- Certifications
Do NOT expect professional experience.
Use student-friendly language.
"""
    else:
        mode_instruction = """
The candidate is a PROFESSIONAL applying for a JOB.
Focus on:
- Work experience
- Achievements with metrics
- Industry tools & frameworks
- ATS optimization
Use professional tone.
"""

    prompt = f"""
You are a professional resume writer and career coach.

{mode_instruction}

TASKS:
1. Analyze the resume against the job description
2. Identify mistakes, gaps, and weak points
3. Rewrite the resume to be job-ready
4. Optimize it for ATS systems

OUTPUT FORMAT (STRICT):

Match Score: <number>

Issues Found:
- issue 1
- issue 2

Improvements Made:
- improvement 1
- improvement 2

Improved Resume:
Write a complete, clean, professional resume.
Use sections:
Summary
Skills
Experience / Projects
Education

Do NOT include explanations inside the resume.

Resume:
{resume_text}

Job Description:
{job_description}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=1200,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        print("AI ERROR:", e)
        return "Analysis failed. Please try again later."

from flask import Flask, render_template, request, send_file
from utils.pdf_reader import extract_text_from_pdf
from utils.ai_analyzer import analyze_and_improve_resume
from utils.pdf_generator import generate_resume_pdf
import re

app = Flask(__name__)


def parse_output(text):
    data = {
        "score": "N/A",
        "issues": [],
        "improvements": [],
        "resume": "",
        "error": None
    }

    if text.startswith("Analysis failed"):
        data["error"] = text
        return data

    score = re.search(r"Match Score:\s*(\d+)", text)
    if score:
        data["score"] = score.group(1)

    issues = re.search(r"Issues Found:(.*?)(Improvements Made:)", text, re.S)
    if issues:
        data["issues"] = [
            i.strip("- ").strip()
            for i in issues.group(1).split("\n")
            if i.strip()
        ]

    improvements = re.search(r"Improvements Made:(.*?)(Improved Resume:)", text, re.S)
    if improvements:
        data["improvements"] = [
            i.strip("- ").strip()
            for i in improvements.group(1).split("\n")
            if i.strip()
        ]

    resume = re.search(r"Improved Resume:(.*)", text, re.S)
    if resume:
        data["resume"] = resume.group(1).strip()

    return data


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST" and "resume" in request.files:
        resume_file = request.files.get("resume")
        job_description = request.form.get("job_description")
        mode = request.form.get("mode")

        resume_text = extract_text_from_pdf(resume_file)
        raw = analyze_and_improve_resume(resume_text, job_description, mode)
        result = parse_output(raw)

    return render_template("index.html", result=result)


@app.route("/download", methods=["POST"])
def download():
    resume_text = request.form.get("resume_text")
    template = request.form.get("template")

    pdf_path = generate_resume_pdf(resume_text, template)
    return send_file(pdf_path, as_attachment=True)


if __name__ == "__main__":
    app.run()

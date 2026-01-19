from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, HexColor


def generate_resume_pdf(resume_text, template="classic"):
    file_path = "generated_resume.pdf"

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    left = 50
    right = width - 50
    y = height - 50

    if template == "modern":
        name_size = 20
        heading_size = 14
        body_size = 11
        line_gap = 16
        section_gap = 24
        accent = HexColor("#2563eb")
        center_header = True
    else:  # classic
        name_size = 18
        heading_size = 13
        body_size = 10
        line_gap = 14
        section_gap = 18
        accent = black
        center_header = False

    def new_page():
        nonlocal y
        c.showPage()
        y = height - 50
        c.setFont("Helvetica", body_size)

    # Split resume into lines
    lines = resume_text.split("\n")

    # ===== HEADER (NAME BLOCK) =====
    name = lines[0] if lines else "FIRST NAME LAST NAME"

    c.setFont("Helvetica-Bold", name_size)
    c.setFillColor(accent)

    if center_header:
        c.drawCentredString(width / 2, y, name.upper())
    else:
        c.drawString(left, y, name.upper())

    y -= 20
    c.setLineWidth(1)
    c.line(left, y, right, y)
    y -= section_gap

    c.setFont("Helvetica", body_size)
    c.setFillColor(black)

    # ===== BODY =====
    for raw in lines[1:]:
        line = raw.strip()

        if not line:
            y -= line_gap // 2
            continue

        if y < 60:
            new_page()

        # Section headings
        if line.upper() in [
            "SUMMARY",
            "SKILLS",
            "EXPERIENCE",
            "PROJECTS",
            "EDUCATION",
            "CERTIFICATIONS"
        ]:
            c.setFont("Helvetica-Bold", heading_size)
            c.setFillColor(accent)

            if center_header:
                c.drawCentredString(width / 2, y, line.upper())
            else:
                c.drawString(left, y, line.upper())

            y -= 6
            c.setLineWidth(0.6)
            c.line(left, y, right, y)
            y -= section_gap

            c.setFont("Helvetica", body_size)
            c.setFillColor(black)
            continue

        # Bullet points
        if line.startswith("-"):
            c.drawString(left + 12, y, "• " + line[1:].strip())
        else:
            c.drawString(left, y, line)

        y -= line_gap

    c.save()
    return file_path

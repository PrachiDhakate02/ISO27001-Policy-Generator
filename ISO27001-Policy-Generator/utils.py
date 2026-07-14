from docx import Document
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_txt(policies):
    return "\n\n" + "=" * 80 + "\n\n".join(policies)


def generate_docx(policies):
    document = Document()

    document.add_heading("ISO 27001 Policies", level=1)

    for policy in policies:
        document.add_page_break()
        document.add_paragraph(policy)

    buffer = BytesIO()
    document.save(buffer)
    buffer.seek(0)

    return buffer


def generate_pdf(policies):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>ISO 27001 Policies</b>", styles["Title"]))

    for policy in policies:

        story.append(Paragraph(policy.replace("\n", "<br/>"), styles["BodyText"]))

    pdf.build(story)

    buffer.seek(0)

    return buffer
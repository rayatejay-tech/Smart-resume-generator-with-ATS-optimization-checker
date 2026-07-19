from reportlab.pdfgen import canvas

def generate_pdf(resume):
    pdf = canvas.Canvas("Resume.pdf")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(200, 800, "SMART RESUME")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 760, f"Name: {resume.name}")
    pdf.drawString(50, 740, f"Email: {resume.email}")
    pdf.drawString(50, 720, f"Phone: {resume.phone}")
    pdf.drawString(50, 700, f"Education: {resume.education}")
    pdf.drawString(50, 680, f"Skills: {resume.skills}")
    pdf.drawString(50, 660, f"Experience: {resume.experience}")
    pdf.drawString(50, 640, f"Projects: {resume.projects}")
    pdf.drawString(50, 620, f"Objective: {resume.objective}")
    pdf.drawString(50, 600, f"ATS Score: {resume.ats_score}%")

    pdf.save()
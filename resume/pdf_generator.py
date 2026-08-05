from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Resume

def generate_pdf(request, id):
    resume = Resume.objects.get(id=id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.name}.pdf"'

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 18)
    p.drawString(100, 800, "Smart Resume")

    p.setFont("Helvetica", 12)
    p.drawString(50, 760, f"Name: {resume.name}")
    p.drawString(50, 740, f"Email: {resume.email}")
    p.drawString(50, 720, f"Phone: {resume.phone}")
    p.drawString(50, 700, f"Education: {resume.education}")
    p.drawString(50, 680, f"Skills: {resume.skills}")
    p.drawString(50, 660, f"Experience: {resume.experience}")
    p.drawString(50, 640, f"Projects: {resume.projects}")
    p.drawString(50, 620, f"ATS Score: {resume.ats_score}")

    p.save()

    return response
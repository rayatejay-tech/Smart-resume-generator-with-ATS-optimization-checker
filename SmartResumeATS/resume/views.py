from django.shortcuts import render
from .forms import ResumeForm
from .ats_checker import ATSChecker
from .pdf_generator import generate_pdf
from .mongodb import save_resume_mongodb
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ResumeSerializer
from .models import Resume

def home(request):
    if request.method == "POST":
        form = ResumeForm(request.POST)
        if form.is_valid():

            resume = form.save(commit=False)

            job_skills = "python,django,mongodb,html,css"

            checker = ATSChecker()
            score, matched = checker.check(resume.skills, job_skills)

            resume.ats_score = score
            resume.save()

            resume.ats_score = score
            resume.save()

        save_resume_mongodb({
            "name": resume.name,
            "email": resume.email,
            "phone": resume.phone,
            "education": resume.education,
            "skills": resume.skills,
            "experience": resume.experience,
            "projects": resume.projects,
            "objective": resume.objective,
            "ats_score": resume.ats_score
        })

        generate_pdf(resume)

        return render(request, "success.html", {
          "score": score,
          "matched": matched
        })

        generate_pdf(resume)
            
        return render(request, "success.html", {
                "score": score,
                "matched": matched
            })
    else:
        form = ResumeForm
        
        return render(request, "home.html", {"form": form})
    
@api_view(['GET'])
def resume_api(request):
  resumes = Resume.objects.all()
  serializer = ResumeSerializer(resumes, many=True)
  return Response(serializer.data)
    
    
    
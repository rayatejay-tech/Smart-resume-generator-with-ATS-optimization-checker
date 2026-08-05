from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

import resume

from .forms import ResumeForm
from .ats_checker import ATSChecker
from .models import Resume
from .serializers import ResumeSerializer
from .pdf_generator import generate_pdf
from django.shortcuts import get_object_or_404, redirect
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import redirect


def home(request):
    if request.method == "POST":

        form = ResumeForm(request.POST)

        if form.is_valid():

            resume = form.save(commit=False)

            job_skills = "python,django,mongodb,html,css"

        

            print("Resume Skills:", resume.skills)
            print("Job Skills:", job_skills)

            checker = ATSChecker()

            score, matched = checker.check(resume.skills, job_skills)

            print("Score:", score)
            print("Matched:", matched)


            resume.ats_score = score

            resume.save()

            return render(request, "success.html", {
                "score": score,
                "matched": matched
            })

    else:
        form = ResumeForm()

    return render(request, "home.html", {
        "form": form
    })


@api_view(["GET"])
def resume_api(request):
    resumes = Resume.objects.all()
    serializer = ResumeSerializer(resumes, many=True)
    return Response(serializer.data)

def download_resume(request, id):
    return generate_pdf(request, id)

def edit_resume(request, id):
    resume = get_object_or_404(Resume, id=id)

    if request.method == "POST":
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            return redirect("/dashboard/")
    else:
        form = ResumeForm(instance=resume)

    return render(request, "home.html", {"form": form})


def delete_resume(request, id):
    resume = get_object_or_404(Resume, id=id)
    resume.delete()
    return redirect("/dashboard/")

def edit_resume(request, id):

    resume = get_object_or_404(Resume, id=id)

    if request.method == "POST":
        form = ResumeForm(request.POST, instance=resume)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = ResumeForm(instance=resume)

    return render(request, "home.html", {
        "form": form
    })


def delete_resume(request, id):

    resume = get_object_or_404(Resume, id=id)
    resume.delete()

    return redirect("dashboard")
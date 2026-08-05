from django.shortcuts import render
from resume.models import Resume
from django.db.models import Avg, Max, Q

def dashboard(request):

    # Search text
    search = request.GET.get("search")

    # Get all resumes
    resumes = Resume.objects.all()

    # Apply search filter
    if search:
        resumes = resumes.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search)
        )

    # Dashboard statistics
    total = resumes.count()
    average = resumes.aggregate(Avg("ats_score"))["ats_score__avg"] or 0
    highest = resumes.aggregate(Max("ats_score"))["ats_score__max"] or 0

    context = {
        "total": total,
        "average": round(average, 2),
        "highest": highest,
        "resumes": resumes,
    }

    return render(request, "dashboard.html", context)
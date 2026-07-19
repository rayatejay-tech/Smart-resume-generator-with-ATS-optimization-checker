from django.db import models

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    education = models.TextField()
    skills = models.TextField()
    experience = models.TextField()
    projects = models.TextField()
    objective = models.TextField()

    ats_score = models.IntegerField(default=0)

    def __str__(self):
        return self.name
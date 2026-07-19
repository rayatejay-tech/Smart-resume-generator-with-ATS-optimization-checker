class ATSChecker:

    def check(self, resume_skills, job_skills):

        resume = [skill.strip().lower() for skill in resume_skills.split(",")]
        job = [skill.strip().lower() for skill in job_skills.split(",")]

        matched = [skill for skill in resume if skill in job]

        if len(job) == 0:
            score = 0
        else:
            score = int((len(matched) / len(job)) * 100)

        return score, matched
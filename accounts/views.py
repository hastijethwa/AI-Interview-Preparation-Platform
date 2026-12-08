from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.http import HttpResponse
from pathlib import Path

import fitz

from .forms import RegistrationForm
from .ats import analyze_resume
from .models import ResumeProject, WorkExperience, ResumeSkill


# =========================================================
# HELPER — ANALYZE CURRENT RESUME + USER ADDITIONS
# =========================================================

def get_resume_analysis(request):

    resume_text = request.session.get(
        "resume_text",
        ""
    )

    if not resume_text:
        return None

    # Analyze original uploaded resume
    analysis = analyze_resume(resume_text)

    # -----------------------------------------------------
    # USER ADDED SKILLS
    # -----------------------------------------------------

    saved_skills = ResumeSkill.objects.filter(
        user=request.user
    )

    user_skills = [
        skill.skill for skill in saved_skills
    ]

    # Combine detected + manually added skills
    all_skills = list(
        dict.fromkeys(
            analysis.get("skills", []) + user_skills
        )
    )

    # -----------------------------------------------------
    # USER PROJECTS
    # -----------------------------------------------------

    projects = ResumeProject.objects.filter(
        user=request.user
    )

    # -----------------------------------------------------
    # USER EXPERIENCE
    # -----------------------------------------------------

    experiences = WorkExperience.objects.filter(
        user=request.user
    )

    # -----------------------------------------------------
    # UPDATE SECTIONS BASED ON USER ADDITIONS
    # -----------------------------------------------------

    sections = analysis.get(
        "sections",
        {}
    ).copy()

    if projects.exists():
        sections["Projects"] = True

    if experiences.exists():
        sections["Work Experience"] = True

    if all_skills:
        sections["Technical Skills"] = True

    # -----------------------------------------------------
    # MISSING SECTIONS
    # -----------------------------------------------------

    missing_sections = [
        section
        for section, found in sections.items()
        if not found
    ]

    # -----------------------------------------------------
    # PROJECT DETECTION
    # -----------------------------------------------------

    detected_projects = analysis.get(
        "projects",
        {
            "found": False,
            "count": 0
        }
    ).copy()

    if projects.exists():
        detected_projects["found"] = True
        detected_projects["count"] = projects.count()

    # -----------------------------------------------------
    # EXPERIENCE DETECTION
    # -----------------------------------------------------

    detected_experience = analysis.get(
        "experience",
        {
            "found": False,
            "count": 0
        }
    ).copy()

    if experiences.exists():
        detected_experience["found"] = True
        detected_experience["count"] = experiences.count()

    # -----------------------------------------------------
    # ATS SCORE
    # -----------------------------------------------------

    score = 0

    if sections.get("Contact Information"):
        score += 10

    if sections.get("Summary / Objective"):
        score += 10

    if sections.get("Education"):
        score += 10

    if sections.get("Technical Skills"):
        score += 15

    if detected_projects["found"]:
        score += 15

    if detected_experience["found"]:
        score += 15

    if sections.get("Certifications"):
        score += 5

    if sections.get("Achievements"):
        score += 5

    # Skill bonus
    if len(all_skills) >= 5:
        score += 10

    elif len(all_skills) >= 3:
        score += 5

    word_count = len(
        resume_text.split()
    )

    if 250 <= word_count <= 900:
        score += 5

    score = min(
        score,
        100
    )

    # -----------------------------------------------------
    # IMPROVEMENT SUGGESTIONS
    # -----------------------------------------------------

    suggestions = []

    if not sections.get("Summary / Objective"):
        suggestions.append(
            "Add a strong professional summary describing your "
            "career goal, technical strengths and experience."
        )

    if not sections.get("Technical Skills"):
        suggestions.append(
            "Add a dedicated Technical Skills section."
        )

    if len(all_skills) < 5:
        suggestions.append(
            "Add more relevant technical skills that match "
            "your target job."
        )

    if not detected_projects["found"]:
        suggestions.append(
            "Add 2–3 relevant projects with technologies used "
            "and measurable results."
        )

    if not detected_experience["found"]:
        suggestions.append(
            "Add internship or work experience if applicable."
        )

    if not sections.get("Certifications"):
        suggestions.append(
            "Add relevant certifications or training."
        )

    if not sections.get("Achievements"):
        suggestions.append(
            "Add important achievements, awards or competitions."
        )

    if not sections.get("Contact Information"):
        suggestions.append(
            "Add professional contact information such as "
            "email, phone and LinkedIn."
        )

    if word_count < 250:
        suggestions.append(
            "Your resume is quite short. Add relevant projects, "
            "skills and achievements."
        )

    if word_count > 900:
        suggestions.append(
            "Your resume may be too long. Remove information "
            "that is not relevant to your target position."
        )

    return {
        "ats_score": score,
        "skills": all_skills,
        "sections": sections,
        "missing_sections": missing_sections,
        "suggestions": suggestions,
        "projects": projects,
        "experiences": experiences,
        "detected_projects": detected_projects,
        "detected_experience": detected_experience,
        "word_count": word_count,
    }


# =========================================================
# RESUME ANALYSIS
# =========================================================

@login_required
def resume_analysis(request):

    if request.method == "POST":

        resume = request.FILES.get(
            "resume"
        )

        if resume:

            # -------------------------------------------------
            # CREATE MEDIA FOLDER
            # -------------------------------------------------
            #
            # settings.MEDIA_ROOT is a string.
            # Convert it to Path before using mkdir().
            # -------------------------------------------------

            media_folder = Path(
                settings.MEDIA_ROOT
            )

            media_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            # -------------------------------------------------
            # SAVE UPLOADED FILE
            # -------------------------------------------------

            file_path = (
                media_folder /
                resume.name
            )

            with open(
                file_path,
                "wb+"
            ) as destination:

                for chunk in resume.chunks():

                    destination.write(
                        chunk
                    )

            # -------------------------------------------------
            # EXTRACT PDF
            # -------------------------------------------------

            pdf_document = fitz.open(
                file_path
            )

            extracted_text = ""

            for page in pdf_document:

                extracted_text += (
                    page.get_text()
                )

            pdf_document.close()

            # -------------------------------------------------
            # SAVE CURRENT RESUME TEXT
            # -------------------------------------------------

            request.session["resume_text"] = (
                extracted_text
            )

            request.session["resume_filename"] = (
                resume.name
            )

            # -------------------------------------------------
            # ANALYZE RESUME
            # -------------------------------------------------

            analysis = get_resume_analysis(
                request
            )

            return render(
                request,
                "accounts/resume_analysis.html",
                {
                    "success":
                        "Resume uploaded successfully!",

                    "filename":
                        resume.name,

                    **analysis,
                }
            )

    # ---------------------------------------------------------
    # GET REQUEST
    # ---------------------------------------------------------

    analysis = get_resume_analysis(
        request
    )

    context = {}

    if analysis:
        context.update(
            analysis
        )

    context["filename"] = request.session.get(
        "resume_filename",
        ""
    )

    return render(
        request,
        "accounts/resume_analysis.html",
        context
    )


# =========================================================
# ADD SKILL
# =========================================================

@login_required
def add_skill(request):

    if request.method == "POST":

        skill = request.POST.get(
            "skill",
            ""
        ).strip()

        if skill:

            already_exists = ResumeSkill.objects.filter(
                user=request.user,
                skill__iexact=skill
            ).exists()

            if not already_exists:

                ResumeSkill.objects.create(
                    user=request.user,
                    skill=skill
                )

    return redirect(
        "resume_analysis"
    )


# =========================================================
# DELETE SKILL
# =========================================================

@login_required
def delete_skill(
    request,
    skill_id
):

    skill = get_object_or_404(
        ResumeSkill,
        id=skill_id,
        user=request.user
    )

    skill.delete()

    return redirect(
        "resume_analysis"
    )


# =========================================================
# RECALCULATE ATS
# =========================================================

@login_required
def recalculate_ats(request):

    return redirect(
        "resume_analysis"
    )


# =========================================================
# ADD PROJECT
# =========================================================

@login_required
def add_project(request):

    if request.method == "POST":

        title = request.POST.get(
            "title",
            ""
        ).strip()

        technologies = request.POST.get(
            "technologies",
            ""
        ).strip()

        description = request.POST.get(
            "description",
            ""
        ).strip()

        if (
            title
            and technologies
            and description
        ):

            ResumeProject.objects.create(
                user=request.user,
                title=title,
                technologies=technologies,
                description=description
            )

    return redirect(
        "resume_analysis"
    )


# =========================================================
# EDIT PROJECT
# =========================================================

@login_required
def edit_project(
    request,
    project_id
):

    project = get_object_or_404(
        ResumeProject,
        id=project_id,
        user=request.user
    )

    if request.method == "POST":

        project.title = request.POST.get(
            "title",
            project.title
        )

        project.technologies = request.POST.get(
            "technologies",
            project.technologies
        )

        project.description = request.POST.get(
            "description",
            project.description
        )

        project.save()

        return redirect(
            "resume_analysis"
        )

    return render(
        request,
        "accounts/edit_project.html",
        {
            "project": project
        }
    )


# =========================================================
# DELETE PROJECT
# =========================================================

@login_required
def delete_project(
    request,
    project_id
):

    project = get_object_or_404(
        ResumeProject,
        id=project_id,
        user=request.user
    )

    project.delete()

    return redirect(
        "resume_analysis"
    )


# =========================================================
# ADD WORK EXPERIENCE
# =========================================================

@login_required
def add_experience(request):

    if request.method == "POST":

        company = request.POST.get(
            "company",
            ""
        ).strip()

        job_title = request.POST.get(
            "job_title",
            ""
        ).strip()

        duration = request.POST.get(
            "duration",
            ""
        ).strip()

        description = request.POST.get(
            "description",
            ""
        ).strip()

        if (
            company
            and job_title
            and duration
            and description
        ):

            WorkExperience.objects.create(
                user=request.user,
                company=company,
                job_title=job_title,
                duration=duration,
                description=description
            )

    return redirect(
        "resume_analysis"
    )


# =========================================================
# EDIT WORK EXPERIENCE
# =========================================================

@login_required
def edit_experience(
    request,
    experience_id
):

    experience = get_object_or_404(
        WorkExperience,
        id=experience_id,
        user=request.user
    )

    if request.method == "POST":

        experience.company = request.POST.get(
            "company",
            experience.company
        )

        experience.job_title = request.POST.get(
            "job_title",
            experience.job_title
        )

        experience.duration = request.POST.get(
            "duration",
            experience.duration
        )

        experience.description = request.POST.get(
            "description",
            experience.description
        )

        experience.save()

        return redirect(
            "resume_analysis"
        )

    return render(
        request,
        "accounts/edit_experience.html",
        {
            "experience": experience
        }
    )


# =========================================================
# DELETE WORK EXPERIENCE
# =========================================================

@login_required
def delete_experience(
    request,
    experience_id
):

    experience = get_object_or_404(
        WorkExperience,
        id=experience_id,
        user=request.user
    )

    experience.delete()

    return redirect(
        "resume_analysis"
    )


# =========================================================
# DOWNLOAD FINAL RESUME PDF
# =========================================================

@login_required
def download_resume(request):

    analysis = get_resume_analysis(
        request
    )

    if not analysis:

        return redirect(
            "resume_analysis"
        )

    response = HttpResponse(
        content_type="application/pdf"
    )

    response[
        "Content-Disposition"
    ] = (
        'attachment; filename="final_resume.pdf"'
    )

    pdf = fitz.open()

    page = pdf.new_page()

    y = 50

    page.insert_text(
        (50, y),
        "FINAL RESUME",
        fontsize=22
    )

    y += 40

    # -----------------------------------------------------
    # ATS SCORE
    # -----------------------------------------------------

    page.insert_text(
        (50, y),
        f"ATS Score: {analysis['ats_score']}/100",
        fontsize=14
    )

    y += 30

    # -----------------------------------------------------
    # SKILLS
    # -----------------------------------------------------

    page.insert_text(
        (50, y),
        "TECHNICAL SKILLS",
        fontsize=15
    )

    y += 25

    skills_text = ", ".join(
        analysis["skills"]
    )

    page.insert_textbox(
        (50, y, 550, y + 50),
        skills_text,
        fontsize=11
    )

    y += 60

    # -----------------------------------------------------
    # PROJECTS
    # -----------------------------------------------------

    if analysis["projects"].exists():

        page.insert_text(
            (50, y),
            "PROJECTS",
            fontsize=15
        )

        y += 25

        for project in analysis["projects"]:

            page.insert_text(
                (50, y),
                project.title,
                fontsize=12
            )

            y += 18

            page.insert_textbox(
                (50, y, 550, y + 45),
                f"Technologies: {project.technologies}\n"
                f"{project.description}",
                fontsize=10
            )

            y += 65

            if y > 730:

                page = pdf.new_page()

                y = 50

    # -----------------------------------------------------
    # EXPERIENCE
    # -----------------------------------------------------

    if analysis["experiences"].exists():

        page.insert_text(
            (50, y),
            "WORK EXPERIENCE",
            fontsize=15
        )

        y += 25

        for experience in analysis["experiences"]:

            page.insert_text(
                (50, y),
                f"{experience.job_title} - "
                f"{experience.company}",
                fontsize=12
            )

            y += 18

            page.insert_text(
                (50, y),
                experience.duration,
                fontsize=10
            )

            y += 18

            page.insert_textbox(
                (50, y, 550, y + 50),
                experience.description,
                fontsize=10
            )

            y += 70

            if y > 730:

                page = pdf.new_page()

                y = 50

    # -----------------------------------------------------
    # SAVE PDF TO RESPONSE
    # -----------------------------------------------------

    pdf.save(
        response
    )

    pdf.close()

    return response


# =========================================================
# HOME
# =========================================================

def home(request):

    return render(
        request,
        "accounts/home.html"
    )


# =========================================================
# REGISTER
# =========================================================

def register(request):

    if request.method == "POST":

        form = RegistrationForm(
            request.POST
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            return redirect(
                "dashboard"
            )

    else:

        form = RegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )


# =========================================================
# LOGIN
# =========================================================

def user_login(request):

    if request.method == "POST":

        username = request.POST.get(
            "username"
        )

        password = request.POST.get(
            "password"
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                "dashboard"
            )

        return render(
            request,
            "accounts/login.html",
            {
                "error":
                    "Invalid username or password."
            }
        )

    return render(
        request,
        "accounts/login.html"
    )


# =========================================================
# DASHBOARD
# =========================================================

@login_required
def dashboard(request):

    projects_count = ResumeProject.objects.filter(
        user=request.user
    ).count()

    experience_count = WorkExperience.objects.filter(
        user=request.user
    ).count()

    skills_count = ResumeSkill.objects.filter(
        user=request.user
    ).count()

    return render(
        request,
        "accounts/dashboard.html",
        {
            "projects_count":
                projects_count,

            "experience_count":
                experience_count,

            "skills_count":
                skills_count,
        }
    )


# =========================================================
# LOGOUT
# =========================================================

def user_logout(request):

    logout(
        request
    )

    return redirect(
        "login"
    )


# =========================================================
# MODULE 2 — AI MOCK INTERVIEW
# INTERVIEW SELECTION
# =========================================================

def interview_selection(request):

    return render(
        request,
        "accounts/interview_selection.html"
    )


# =========================================================
# MODULE 2 — AI MOCK INTERVIEW
# INTERVIEW QUESTIONS
# =========================================================

TECHNICAL_QUESTIONS = [

    "What is inheritance in Object-Oriented Programming?",

    "What is polymorphism?",

    "What is encapsulation?",

    "What is a primary key in a database?",

    "What is machine learning?",
]


def start_interview(request):

    if request.method == "POST":

        interview_type = request.POST.get(
            "interview_type",
            "Technical Interview"
        )

        difficulty = request.POST.get(
            "difficulty",
            "Medium"
        )

        question_count = int(
            request.POST.get(
                "question_count",
                5
            )
        )

        request.session["interview_type"] = (
            interview_type
        )

        request.session["difficulty"] = (
            difficulty
        )

        request.session["question_count"] = (
            question_count
        )

        request.session["current_question"] = 0

        request.session["interview_answers"] = []

        return redirect(
            "mock_interview"
        )

    return redirect(
        "interview_selection"
    )
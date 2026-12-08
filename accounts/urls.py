from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    # =====================================================
    # MODULE 1 — RESUME ANALYSIS
    # =====================================================

    path(
        "resume-analysis/",
        views.resume_analysis,
        name="resume_analysis"
    ),

    # Skills
    path(
        "add-skill/",
        views.add_skill,
        name="add_skill"
    ),

    path(
        "delete-skill/<int:skill_id>/",
        views.delete_skill,
        name="delete_skill"
    ),

    path(
        "recalculate-ats/",
        views.recalculate_ats,
        name="recalculate_ats"
    ),

    # Projects
    path(
        "add-project/",
        views.add_project,
        name="add_project"
    ),

    path(
        "edit-project/<int:project_id>/",
        views.edit_project,
        name="edit_project"
    ),

    path(
        "delete-project/<int:project_id>/",
        views.delete_project,
        name="delete_project"
    ),

    # Experience
    path(
        "add-experience/",
        views.add_experience,
        name="add_experience"
    ),

    path(
        "edit-experience/<int:experience_id>/",
        views.edit_experience,
        name="edit_experience"
    ),

    path(
        "delete-experience/<int:experience_id>/",
        views.delete_experience,
        name="delete_experience"
    ),

    # Final PDF
    path(
        "download-resume/",
        views.download_resume,
        name="download_resume"
    ),

    # =====================================================
    # MODULE 2 — AI MOCK INTERVIEW
    # =====================================================

    path(
        "mock-interview/",
        views.interview_selection,
        name="interview_selection"
    ),

    path(
        "mock-interview/start/",
        views.start_interview,
        name="start_interview"
    ),
]
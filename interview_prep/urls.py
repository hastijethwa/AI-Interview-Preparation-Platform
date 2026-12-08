from django.urls import path

from . import views


urlpatterns = [

    # =====================================================
    # INTERVIEW HOME
    # =====================================================

    path(
        "",
        views.interview_home,
        name="interview_home"
    ),


    # =====================================================
    # GENERATE INTERVIEW
    # =====================================================

    path(
        "generate/",
        views.generate_interview,
        name="generate_interview"
    ),


    # =====================================================
    # SUBMIT INTERVIEW
    # =====================================================

    path(
        "submit/",
        views.submit_interview,
        name="submit_interview"
    ),


    # =====================================================
    # INTERVIEW HISTORY
    # =====================================================

    path(
        "history/",
        views.interview_history,
        name="interview_history"
    ),


    # =====================================================
    # INTERVIEW DETAIL
    # =====================================================

    path(
        "history/<int:interview_id>/",
        views.interview_detail,
        name="interview_detail"
    ),


    # =====================================================
    # DELETE INTERVIEW
    # =====================================================

    path(
        "history/<int:interview_id>/delete/",
        views.delete_interview,
        name="delete_interview"
    ),


    # =====================================================
    # PERFORMANCE DASHBOARD
    # =====================================================

    path(
        "performance/",
        views.performance_dashboard,
        name="performance_dashboard"
    ),

]
from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Max, Min

from .models import Interview
from .ai_generator import generate_interview_questions
from .ai_evaluator import evaluate_interview_answers


# =========================================================
# INTERVIEW HOME
# =========================================================

def interview_home(request):

    # -----------------------------------------------------
    # GET RESUME TEXT
    # -----------------------------------------------------

    resume_text = request.session.get(
        "resume_text",
        ""
    )

    # -----------------------------------------------------
    # GET CANDIDATE NAME
    # -----------------------------------------------------

    candidate_name = request.session.get(
        "candidate_name",
        "Interview Candidate"
    )

    # -----------------------------------------------------
    # GET JOB ROLE
    #
    # Try session first.
    # Then try GET parameter.
    # -----------------------------------------------------

    job_role = request.session.get(
        "job_role",
        ""
    ).strip()

    if not job_role:

        job_role = request.GET.get(
            "job_role",
            ""
        ).strip()

    # -----------------------------------------------------
    # IMPORTANT:
    # If registration/job role is not stored in session,
    # use a safe default so the interview button does
    # not get stuck on the same page.
    #
    # You can change this later to a dropdown.
    # -----------------------------------------------------

    if not job_role:

        job_role = "Data Analyst"

        request.session["job_role"] = job_role

    # -----------------------------------------------------
    # RESUME STATUS
    # -----------------------------------------------------

    resume = bool(resume_text)

    # -----------------------------------------------------
    # DEBUG
    # -----------------------------------------------------

    print("\n========== INTERVIEW HOME DEBUG ==========")
    print("Candidate:", candidate_name)
    print("Job Role:", job_role)
    print("Resume Available:", resume)
    print("Resume Text Length:", len(resume_text))
    print("==========================================\n")

    # -----------------------------------------------------
    # CONTEXT
    # -----------------------------------------------------

    context = {

        "candidate_name":
            candidate_name,

        "job_role":
            job_role,

        "resume":
            resume,

        "resume_text":
            resume_text,

    }

    return render(

        request,

        "interview_prep/interview.html",

        context
    )


# =========================================================
# GENERATE INTERVIEW
# =========================================================

def generate_interview(request):

    # -----------------------------------------------------
    # ONLY POST IS ALLOWED
    # -----------------------------------------------------

    if request.method != "POST":

        return render(

            request,

            "interview_prep/interview.html"
        )

    # =====================================================
    # INTERVIEW CATEGORY
    # =====================================================

    category = request.POST.get(
        "category",
        "technical"
    ).strip()

    # =====================================================
    # QUESTION COUNT
    # =====================================================

    question_count = request.POST.get(
        "question_count",
        "5"
    )

    try:

        question_count = int(
            question_count
        )

    except (
        ValueError,
        TypeError
    ):

        question_count = 5

    question_count = max(
        1,
        min(question_count, 20)
    )

    # =====================================================
    # JOB ROLE
    # =====================================================
    #
    # Priority:
    #
    # 1. POST job_role
    # 2. Session job_role
    # 3. GET job_role
    # 4. Data Analyst fallback
    #
    # This prevents the Start Interview button from
    # returning to the same page because of a missing
    # session value.
    # =====================================================

    job_role = request.POST.get(
        "job_role",
        ""
    ).strip()

    if not job_role:

        job_role = request.session.get(
            "job_role",
            ""
        ).strip()

    if not job_role:

        job_role = request.GET.get(
            "job_role",
            ""
        ).strip()

    if not job_role:

        job_role = "Data Analyst"

    # -----------------------------------------------------
    # SAVE ROLE
    # -----------------------------------------------------

    request.session["job_role"] = job_role

    # =====================================================
    # CANDIDATE NAME
    # =====================================================

    candidate_name = request.session.get(
        "candidate_name",
        "Interview Candidate"
    )

    # =====================================================
    # RESUME TEXT
    # =====================================================
    #
    # Member 2's resume analysis module should put the
    # extracted resume text into:
    #
    # request.session["resume_text"]
    #
    # We use that exact text for Ollama.
    # =====================================================

    resume_text = request.session.get(
        "resume_text",
        ""
    )

    # -----------------------------------------------------
    # DEBUG INFORMATION
    # -----------------------------------------------------

    print("\n")
    print("==============================================")
    print("       INTERVIEW GENERATION DEBUG")
    print("==============================================")

    print("REQUEST METHOD:", request.method)

    print("POST DATA:")
    print(request.POST)

    print("----------------------------------------------")

    print("CANDIDATE NAME:")
    print(candidate_name)

    print("----------------------------------------------")

    print("JOB ROLE:")
    print(job_role)

    print("----------------------------------------------")

    print("CATEGORY:")
    print(category)

    print("----------------------------------------------")

    print("QUESTION COUNT:")
    print(question_count)

    print("----------------------------------------------")

    print("RESUME TEXT AVAILABLE:")
    print(bool(resume_text))

    print("----------------------------------------------")

    print("RESUME TEXT LENGTH:")
    print(len(resume_text))

    print("----------------------------------------------")

    if resume_text:

        print("RESUME TEXT PREVIEW:")
        print(resume_text[:1000])

    else:

        print("WARNING: NO RESUME TEXT FOUND IN SESSION.")

    print("==============================================")
    print("\n")

    # =====================================================
    # GENERATE QUESTIONS
    # =====================================================

    questions = generate_interview_questions(

        resume_text=resume_text,

        job_role=job_role,

        category=category,

        question_count=question_count

    )

    # -----------------------------------------------------
    # DEBUG GENERATED QUESTIONS
    # -----------------------------------------------------

    print("\n")
    print("========== GENERATED QUESTIONS DEBUG ==========")

    print(
        "Number of questions:",
        len(questions)
    )

    print(
        "Questions:",
        questions
    )

    print(
        "===============================================\n"
    )

    # =====================================================
    # GENERATION FAILURE
    # =====================================================

    if not questions:

        context = {

            "candidate_name":
                candidate_name,

            "job_role":
                job_role,

            "category":
                category,

            "question_count":
                question_count,

            "questions":
                [],

            "resume":
                bool(resume_text),

            "resume_text":
                resume_text,

            "generation_error":
                True,

        }

        return render(

            request,

            "interview_prep/questions.html",

            context
        )

    # =====================================================
    # SUCCESS
    # =====================================================

    context = {

        "candidate_name":
            candidate_name,

        "job_role":
            job_role,

        "category":
            category,

        "question_count":
            question_count,

        "questions":
            questions,

        "resume":
            bool(resume_text),

        "resume_text":
            resume_text,

    }

    return render(

        request,

        "interview_prep/questions.html",

        context
    )


# =========================================================
# SUBMIT INTERVIEW
# =========================================================

def submit_interview(request):

    if request.method != "POST":

        return render(

            request,

            "interview_prep/interview.html"
        )

    # =====================================================
    # CANDIDATE INFORMATION
    # =====================================================

    candidate_name = request.session.get(
        "candidate_name",
        "Interview Candidate"
    )

    job_role = request.session.get(
        "job_role",
        "Data Analyst"
    )

    category = request.POST.get(
        "category",
        "Technical"
    )

    # =====================================================
    # COLLECT QUESTIONS + ANSWERS
    # =====================================================

    interview_data = []

    index = 0

    while True:

        question_key = (
            f"question_{index}"
        )

        answer_key = (
            f"answer_{index}"
        )

        question = request.POST.get(
            question_key
        )

        answer = request.POST.get(
            answer_key,
            ""
        )

        if question is None:

            break

        interview_data.append({

            "question":
                question.strip(),

            "answer":
                answer.strip()

        })

        index += 1

    # =====================================================
    # SAVE ANSWERS IN SESSION
    # =====================================================

    request.session["interview_answers"] = (
        interview_data
    )

    request.session["interview_candidate"] = (
        candidate_name
    )

    request.session["interview_job_role"] = (
        job_role
    )

    # =====================================================
    # AI EVALUATION
    # =====================================================

    evaluation = evaluate_interview_answers(

        interview_data=interview_data,

        job_role=job_role
    )

    # =====================================================
    # EVALUATION FALLBACK
    # =====================================================

    if not evaluation:

        evaluation = {

            "overall_score":
                0,

            "overall_feedback":
                "AI evaluation could not be completed.",

            "strengths":
                [],

            "improvements":
                [],

            "evaluations":
                []

        }

    # =====================================================
    # AI EVALUATIONS
    # =====================================================

    ai_evaluations = evaluation.get(
        "evaluations",
        []
    )

    final_evaluations = []

    # =====================================================
    # COMBINE QUESTIONS + ANSWERS + AI RESULTS
    # =====================================================

    for index, item in enumerate(
        interview_data,
        start=1
    ):

        ai_result = None

        # -------------------------------------------------
        # FIND AI RESULT
        # -------------------------------------------------

        for result in ai_evaluations:

            if not isinstance(
                result,
                dict
            ):

                continue

            try:

                result_number = int(
                    result.get(
                        "question_number",
                        0
                    )
                )

            except (
                ValueError,
                TypeError
            ):

                result_number = 0

            if result_number == index:

                ai_result = result

                break

        # -------------------------------------------------
        # DEFAULT
        # -------------------------------------------------

        score = 0

        feedback = (
            "No AI feedback was available."
        )

        # -------------------------------------------------
        # GET SCORE
        # -------------------------------------------------

        if ai_result:

            try:

                score = float(
                    ai_result.get(
                        "score",
                        0
                    )
                )

            except (
                ValueError,
                TypeError
            ):

                score = 0

            feedback = str(

                ai_result.get(

                    "feedback",

                    feedback

                )

            ).strip()

        # -------------------------------------------------
        # SCORE LIMIT
        # -------------------------------------------------

        score = max(
            0,
            min(score, 10)
        )

        # -------------------------------------------------
        # COMPLETE RESULT
        # -------------------------------------------------

        final_evaluations.append({

            "question_number":
                index,

            "question":
                item.get(
                    "question",
                    ""
                ),

            "answer":
                item.get(
                    "answer",
                    ""
                ),

            "score":
                score,

            "rating":
                score,

            "feedback":
                feedback

        })

    # =====================================================
    # SAVE COMPLETE EVALUATION
    # =====================================================

    evaluation["evaluations"] = (
        final_evaluations
    )

    request.session["interview_evaluation"] = (
        evaluation
    )

    # =====================================================
    # SAVE INTERVIEW TO DATABASE
    # =====================================================

    interview = Interview.objects.create(

        candidate_name=
            candidate_name,

        job_role=
            job_role,

        category=
            category,

        overall_score=
            evaluation.get(
                "overall_score",
                0
            ),

        overall_feedback=
            evaluation.get(
                "overall_feedback",
                ""
            ),

        interview_data=
            final_evaluations,

        strengths=
            evaluation.get(
                "strengths",
                []
            ),

        areas_for_improvement=
            evaluation.get(
                "improvements",
                []
            )

    )

    # =====================================================
    # SUCCESS PAGE
    # =====================================================

    context = {

        "candidate_name":
            candidate_name,

        "job_role":
            job_role,

        "interview_data":
            interview_data,

        "evaluation":
            evaluation,

        "overall_score":
            evaluation.get(
                "overall_score",
                0
            ),

        "overall_feedback":
            evaluation.get(
                "overall_feedback",
                ""
            ),

        "strengths":
            evaluation.get(
                "strengths",
                []
            ),

        "improvements":
            evaluation.get(
                "improvements",
                []
            ),

        "evaluations":
            final_evaluations,

        "interview":
            interview,

    }

    return render(

        request,

        "interview_prep/submission_success.html",

        context
    )


# =========================================================
# INTERVIEW HISTORY
# =========================================================

def interview_history(request):

    interviews = Interview.objects.all().order_by(
        "-created_at"
    )

    context = {

        "interviews":
            interviews,

    }

    return render(

        request,

        "interview_prep/history.html",

        context
    )


# =========================================================
# INTERVIEW DETAIL
# =========================================================

def interview_detail(
    request,
    interview_id
):

    interview = get_object_or_404(

        Interview,

        id=interview_id
    )

    evaluations = (
        interview.interview_data or []
    )

    context = {

        "interview":
            interview,

        "evaluations":
            evaluations,

        "strengths":
            interview.strengths or [],

        "improvements":
            interview.areas_for_improvement
            or [],

    }

    return render(

        request,

        "interview_prep/interview_detail.html",

        context
    )


# =========================================================
# DELETE INTERVIEW
# =========================================================

def delete_interview(
    request,
    interview_id
):

    interview = get_object_or_404(

        Interview,

        id=interview_id
    )

    # -----------------------------------------------------
    # DELETE
    # -----------------------------------------------------

    if request.method == "POST":

        interview.delete()

        return render(

            request,

            "interview_prep/delete_success.html"
        )

    # -----------------------------------------------------
    # CONFIRMATION
    # -----------------------------------------------------

    context = {

        "interview":
            interview,

    }

    return render(

        request,

        "interview_prep/delete_confirm.html",

        context
    )


# =========================================================
# PERFORMANCE DASHBOARD
# =========================================================

def performance_dashboard(request):

    interviews = Interview.objects.all().order_by(
        "created_at"
    )

    # =====================================================
    # STATISTICS
    # =====================================================

    total_interviews = interviews.count()

    average_score = interviews.aggregate(
        Avg("overall_score")
    )["overall_score__avg"]

    highest_score = interviews.aggregate(
        Max("overall_score")
    )["overall_score__max"]

    lowest_score = interviews.aggregate(
        Min("overall_score")
    )["overall_score__min"]

    # =====================================================
    # LATEST
    # =====================================================

    latest_interview = interviews.order_by(
        "-created_at"
    ).first()

    latest_score = None

    if latest_interview:

        latest_score = (
            latest_interview.overall_score
        )

    # =====================================================
    # STRONGEST
    # =====================================================

    strongest_interview = interviews.order_by(
        "-overall_score"
    ).first()

    # =====================================================
    # WEAKEST
    # =====================================================

    weakest_interview = interviews.order_by(
        "overall_score"
    ).first()

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "interviews":
            interviews,

        "total_interviews":
            total_interviews,

        "average_score":
            average_score,

        "highest_score":
            highest_score,

        "lowest_score":
            lowest_score,

        "latest_score":
            latest_score,

        "latest_interview":
            latest_interview,

        "strongest_interview":
            strongest_interview,

        "weakest_interview":
            weakest_interview,

    }

    return render(

        request,

        "interview_prep/performance_dashboard.html",

        context
    )
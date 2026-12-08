from django.shortcuts import render
from .models import Resume
from .analyzer import analyze_resume
from PyPDF2 import PdfReader


def upload_resume(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        job_role = request.POST.get("job_role")
        resume_file = request.FILES.get("resume_file")

        print("POST DATA:", request.POST)
        print("FILES DATA:", request.FILES)

        # --------------------------------------------------
        # CHECK WHETHER PDF WAS RECEIVED
        # --------------------------------------------------

        if not resume_file:

            return render(
                request,
                "resume_analysis/upload.html",
                {
                    "error": "Resume file was not received. Please select a PDF file."
                }
            )

        # --------------------------------------------------
        # CREATE RESUME OBJECT
        # --------------------------------------------------

        resume = Resume(
            name=name,
            email=email,
            resume_file=resume_file
        )

        # --------------------------------------------------
        # EXTRACT TEXT FROM PDF
        # --------------------------------------------------

        reader = PdfReader(resume_file)

        extracted_text = ""

        for page in reader.pages:
            extracted_text += page.extract_text() or ""

        resume.extracted_text = extracted_text

        # --------------------------------------------------
        # ANALYZE RESUME
        # --------------------------------------------------

        analysis = analyze_resume(
            extracted_text,
            job_role
        )

        # --------------------------------------------------
        # SAVE ATS SCORE
        # --------------------------------------------------

        resume.ats_score = analysis["ats_score"]

        resume.save()

        # ==================================================
        # STORE RESUME INFORMATION IN SESSION
        # ==================================================
        # This allows the Interview Preparation module
        # to access the resume that was just analyzed.

        request.session["resume_id"] = resume.id
        request.session["candidate_name"] = name
        request.session["candidate_email"] = email
        request.session["job_role"] = job_role

        # --------------------------------------------------
        # PREPARE TEMPLATE DATA
        # --------------------------------------------------

        context = {

            # Candidate
            "name": name,
            "email": email,
            "job_role": job_role,

            # ATS
            "ats_score": analysis["ats_score"],

            # Resume Quality
            "word_count": analysis["word_count"],
            "length_status": analysis["length_status"],
            "content_score": analysis["content_score"],
            "formatting_score": analysis["formatting_score"],

            # Content Quality
            "action_verbs": analysis["action_verbs"],
            "action_score": analysis["action_score"],

            "quantifiable_achievements":
                analysis["quantifiable_achievements"],

            "quantity_score":
                analysis["quantity_score"],

            "project_score":
                analysis["project_score"],

            "impact_words":
                analysis["impact_words"],

            "impact_score":
                analysis["impact_score"],

            "weak_phrases":
                analysis["weak_phrases"],

            "professional_score":
                analysis["professional_score"],

            "content_suggestions":
                analysis["content_suggestions"],

            # Skills
            "skills":
                analysis["skills"],

            # Job-specific keywords
            "matched_keywords":
                analysis["matched_keywords"],

            "missing_keywords":
                analysis["missing_keywords"],

            # Resume sections
            "sections":
                analysis["sections"],

            # Contact information
            "email_found":
                analysis["email_found"],

            "phone_found":
                analysis["phone_found"],

            # Final feedback
            "strengths":
                analysis["strengths"],

            "suggestions":
                analysis["suggestions"],

            # Resume object
            "resume":
                resume,
        }

        # --------------------------------------------------
        # SHOW RESULTS
        # --------------------------------------------------

        return render(
            request,
            "resume_analysis/success.html",
            context
        )

    # ------------------------------------------------------
    # UPLOAD PAGE
    # ------------------------------------------------------

    return render(
        request,
        "resume_analysis/upload.html"
    )


def resume_success(request):

    return render(
        request,
        "resume_analysis/success.html"
    )
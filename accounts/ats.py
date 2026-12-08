import re


# =========================================================
# TECHNICAL SKILLS DATABASE
# =========================================================

TECHNICAL_SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "JavaScript",
    "TypeScript",
    "HTML",
    "CSS",
    "Bootstrap",
    "React",
    "Angular",
    "Node.js",
    "Django",
    "Flask",
    "FastAPI",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "SQL",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "Artificial Intelligence",
    "NLP",
    "OpenCV",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Streamlit",
    "MATLAB",
    "REST API",
    "REST APIs",
    "Linux",
    "Kubernetes",
    "Power BI",
    "Tableau",
    "Figma",
]


# =========================================================
# HELPER
# =========================================================

def find_section(text, headings):

    text_lower = text.lower()

    for heading in headings:

        pattern = r"\b" + re.escape(heading.lower()) + r"\b"

        if re.search(pattern, text_lower):
            return True

    return False


# =========================================================
# DETECT TECHNICAL SKILLS
# =========================================================

def detect_skills(text):

    detected = []

    for skill in TECHNICAL_SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text.lower()):

            detected.append(skill)

    return detected


# =========================================================
# DETECT PROJECTS
# =========================================================

def detect_projects(text):

    project_headings = [

        "projects",
        "project experience",
        "academic projects",
        "personal projects",
        "major projects",
        "project work",

    ]

    found = find_section(
        text,
        project_headings
    )

    if not found:

        return {
            "found": False,
            "count": 0,
        }

    # Try to identify project entries
    project_patterns = [

        r"project\s*\d+",
        r"project\s*:",
        r"project\s*-",
        r"academic project",
        r"personal project",

    ]

    count = 0

    for pattern in project_patterns:

        count += len(
            re.findall(
                pattern,
                text,
                re.IGNORECASE
            )
        )

    # Section exists but individual projects
    # could not be detected
    if count == 0:

        count = 1

    return {
        "found": True,
        "count": count,
    }


# =========================================================
# DETECT WORK EXPERIENCE
# =========================================================

def detect_experience(text):

    experience_headings = [

        "work experience",
        "professional experience",
        "employment history",
        "work history",
        "internship experience",
        "internships",
        "experience",

    ]

    found = find_section(
        text,
        experience_headings
    )

    if not found:

        return {
            "found": False,
            "count": 0,
        }

    experience_patterns = [

        r"\bintern\b",
        r"\binternship\b",
        r"\bdeveloper\b",
        r"\bsoftware engineer\b",
        r"\bengineer\b",
        r"\banalyst\b",
        r"\bmanager\b",
        r"\bassociate\b",
        r"\bdesigner\b",

    ]

    count = 0

    for pattern in experience_patterns:

        count += len(
            re.findall(
                pattern,
                text,
                re.IGNORECASE
            )
        )

    if count == 0:

        count = 1

    return {
        "found": True,
        "count": count,
    }


# =========================================================
# ANALYZE RESUME
# =========================================================

def analyze_resume(text):

    text = text.strip()

    text_lower = text.lower()

    words = text.split()

    word_count = len(words)


    # =====================================================
    # SKILLS
    # =====================================================

    skills = detect_skills(text)


    # =====================================================
    # RESUME SECTIONS
    # =====================================================

    sections = {

        "Contact Information": find_section(
            text,
            [
                "email",
                "phone",
                "contact",
                "linkedin",
                "github",
            ]
        ),

        "Summary / Objective": find_section(
            text,
            [
                "summary",
                "objective",
                "profile",
                "about me",
            ]
        ),

        "Education": find_section(
            text,
            [
                "education",
                "academic",
                "qualification",
                "university",
                "college",
            ]
        ),

        "Technical Skills": find_section(
            text,
            [
                "skills",
                "technical skills",
                "technical skill",
                "technologies",
                "programming languages",
            ]
        ),

        "Projects": find_section(
            text,
            [
                "projects",
                "project experience",
                "academic projects",
                "personal projects",
                "major projects",
                "project work",
            ]
        ),

        "Work Experience": find_section(
            text,
            [
                "work experience",
                "professional experience",
                "employment history",
                "work history",
                "internship experience",
                "internships",
            ]
        ),

        "Certifications": find_section(
            text,
            [
                "certifications",
                "certificates",
                "certification",
            ]
        ),

        "Achievements": find_section(
            text,
            [
                "achievements",
                "awards",
                "accomplishments",
            ]
        ),

    }


    # =====================================================
    # PROJECTS
    # =====================================================

    projects = detect_projects(text)


    # =====================================================
    # EXPERIENCE
    # =====================================================

    experience = detect_experience(text)


    # =====================================================
    # ATS SCORE
    # =====================================================

    score = 0


    # Contact
    if sections["Contact Information"]:

        score += 12


    # Summary
    if sections["Summary / Objective"]:

        score += 10


    # Education
    if sections["Education"]:

        score += 12


    # Skills
    if sections["Technical Skills"]:

        score += 15


    # Projects
    if projects["found"]:

        score += 15


    # Experience
    if experience["found"]:

        score += 15


    # Certifications
    if sections["Certifications"]:

        score += 5


    # Achievements
    if sections["Achievements"]:

        score += 4


    # =====================================================
    # SKILL QUALITY BONUS
    # =====================================================

    if len(skills) >= 8:

        score += 7

    elif len(skills) >= 5:

        score += 5

    elif len(skills) >= 3:

        score += 3


    # =====================================================
    # RESUME LENGTH
    # =====================================================

    if 300 <= word_count <= 800:

        score += 5

    elif 200 <= word_count < 300:

        score += 3


    # Maximum score
    score = min(score, 100)


    # =====================================================
    # MISSING SECTIONS
    # =====================================================

    missing_sections = [

        section

        for section, found in sections.items()

        if not found

    ]


    # =====================================================
    # SUGGESTIONS
    # =====================================================

    suggestions = []


    if not sections["Contact Information"]:

        suggestions.append(
            "Add complete contact information including email, phone and LinkedIn."
        )


    if not sections["Summary / Objective"]:

        suggestions.append(
            "Add a short professional summary targeted to the job you want."
        )


    if not sections["Education"]:

        suggestions.append(
            "Add your education details."
        )


    if not sections["Technical Skills"]:

        suggestions.append(
            "Add a dedicated Technical Skills section."
        )


    if len(skills) < 5:

        suggestions.append(
            "Add more relevant technical skills that match your target job."
        )


    if not projects["found"]:

        suggestions.append(
            "Add 2–3 relevant projects with technologies and measurable results."
        )


    if not experience["found"]:

        suggestions.append(
            "Add work experience or internship experience if applicable."
        )


    if not sections["Certifications"]:

        suggestions.append(
            "Add relevant certifications to strengthen your resume."
        )


    if not sections["Achievements"]:

        suggestions.append(
            "Consider adding achievements, awards or important accomplishments."
        )


    if word_count < 250:

        suggestions.append(
            "Your resume appears short. Add relevant project, education or experience details."
        )


    if word_count > 900:

        suggestions.append(
            "Your resume may be too long. Remove information that is not relevant to the target job."
        )


    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {

        "ats_score": score,

        "skills": skills,

        "sections": sections,

        "missing_sections": missing_sections,

        "projects": projects,

        "experience": experience,

        "suggestions": suggestions,

        "word_count": word_count,

    }
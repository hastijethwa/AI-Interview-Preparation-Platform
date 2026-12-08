import re


# ============================================================
# JOB ROLE KEYWORDS
# ============================================================

JOB_ROLE_KEYWORDS = {
    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "power bi",
        "tableau",
        "pandas",
        "numpy",
        "statistics",
        "data visualization",
        "data analysis",
        "machine learning",
    ],

    "AI/ML Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "scikit-learn",
        "numpy",
        "pandas",
        "artificial intelligence",
        "neural networks",
        "nlp",
    ],

    "Software Developer": [
        "python",
        "java",
        "c++",
        "c",
        "sql",
        "git",
        "github",
        "data structures",
        "algorithms",
        "object oriented programming",
        "api",
        "database",
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "django",
        "flask",
        "node.js",
        "sql",
        "mysql",
        "git",
        "github",
        "rest api",
    ],

    "Python Developer": [
        "python",
        "django",
        "flask",
        "pandas",
        "numpy",
        "sql",
        "mysql",
        "git",
        "github",
        "rest api",
        "api",
        "object oriented programming",
    ],
}


# ============================================================
# GENERAL TECHNICAL SKILLS
# ============================================================

GENERAL_SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "php",
    "html",
    "css",
    "django",
    "flask",
    "react",
    "node.js",
    "sql",
    "mysql",
    "sqlite",
    "mongodb",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "git",
    "github",
    "docker",
    "aws",
    "power bi",
    "tableau",
    "excel",
    "nlp",
    "langchain",
    "streamlit",
    "faiss",
    "chromadb",
]


# ============================================================
# ACTION VERBS
# ============================================================

ACTION_VERBS = [
    "develop",
    "developing",
    "developed",
    "implement",
    "implementing",
    "implemented",
    "design",
    "designing",
    "designed",
    "create",
    "creating",
    "created",
    "build",
    "building",
    "built",
    "analyze",
    "analyzing",
    "analyzed",
    "perform",
    "performing",
    "performed",
    "manage",
    "managing",
    "managed",
    "optimize",
    "optimizing",
    "optimized",
    "automate",
    "automating",
    "automated",
    "integrate",
    "integrating",
    "integrated",
    "engineer",
    "engineering",
    "engineered",
    "train",
    "training",
    "trained",
    "process",
    "processing",
    "processed",
    "test",
    "testing",
    "tested",
    "deploy",
    "deploying",
    "deployed",
    "improve",
    "improving",
    "improved",
]


# ============================================================
# IMPACT / RESULT WORDS
# ============================================================

IMPACT_WORDS = [
    "improved",
    "increased",
    "reduced",
    "decreased",
    "optimized",
    "enhanced",
    "saved",
    "accelerated",
    "automated",
    "streamlined",
    "achieved",
    "boosted",
    "generated",
    "delivered",
    "accuracy",
    "performance",
    "efficiency",
    "result",
    "results",
]


# ============================================================
# WEAK PHRASES
# ============================================================

WEAK_PHRASES = [
    "responsible for",
    "worked on",
    "helped with",
    "assisted with",
    "involved in",
    "participated in",
    "duties included",
    "tasked with",
]


# ============================================================
# RESUME SECTIONS
# ============================================================

SECTION_PATTERNS = {
    "education": [
        "education",
        "academic background",
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "internship",
        "employment",
    ],

    "projects": [
        "projects",
        "project",
    ],

    "skills": [
        "skills",
        "technical skills",
        "technical skilss",
    ],

    "certifications": [
        "certifications",
        "certificates",
        "certification",
    ],

    "summary": [
        "summary",
        "professional summary",
        "profile",
        "objective",
    ],
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def contains_word(text, word):
    """
    Detect a complete word or phrase.
    """

    return bool(
        re.search(
            r"\b" + re.escape(word) + r"\b",
            text,
            re.IGNORECASE,
        )
    )


def count_keyword_occurrences(text, keywords):
    """
    Count how many different keywords appear in text.
    """

    found = []

    for keyword in keywords:

        if contains_word(text, keyword):

            found.append(keyword)

    return found


# ============================================================
# SECTION DETECTION
# ============================================================

def detect_sections(text):

    text_lower = text.lower()

    sections = {}

    for section, patterns in SECTION_PATTERNS.items():

        sections[section] = any(
            pattern in text_lower
            for pattern in patterns
        )

    return sections


# ============================================================
# CONTENT QUALITY ANALYSIS
# ============================================================

def analyze_content_quality(text):

    text_lower = text.lower()

    # --------------------------------------------------------
    # ACTION VERBS
    # --------------------------------------------------------

    action_verbs = count_keyword_occurrences(
        text_lower,
        ACTION_VERBS,
    )

    # --------------------------------------------------------
    # QUANTIFIABLE VALUES
    # --------------------------------------------------------

    numbers = re.findall(
        r"\b\d+(?:\.\d+)?%?\b",
        text,
    )

    quantifiable_count = len(numbers)

    # --------------------------------------------------------
    # IMPACT WORDS
    # --------------------------------------------------------

    impact_words = count_keyword_occurrences(
        text_lower,
        IMPACT_WORDS,
    )

    # --------------------------------------------------------
    # WEAK PHRASES
    # --------------------------------------------------------

    weak_phrases = []

    for phrase in WEAK_PHRASES:

        if phrase in text_lower:

            weak_phrases.append(phrase)

    # --------------------------------------------------------
    # PROJECT QUALITY
    # --------------------------------------------------------

    projects_found = bool(
        re.search(
            r"\bprojects?\b",
            text_lower,
        )
    )

    technologies_found = count_keyword_occurrences(
        text_lower,
        GENERAL_SKILLS,
    )

    # --------------------------------------------------------
    # ACTION SCORE / 5
    # --------------------------------------------------------

    if len(action_verbs) >= 6:

        action_score = 5

    elif len(action_verbs) >= 4:

        action_score = 4

    elif len(action_verbs) >= 2:

        action_score = 3

    elif len(action_verbs) >= 1:

        action_score = 2

    else:

        action_score = 0

    # --------------------------------------------------------
    # QUANTIFIABLE SCORE / 5
    # --------------------------------------------------------

    if quantifiable_count >= 10:

        quantity_score = 5

    elif quantifiable_count >= 5:

        quantity_score = 4

    elif quantifiable_count >= 3:

        quantity_score = 3

    elif quantifiable_count >= 1:

        quantity_score = 2

    else:

        quantity_score = 0

    # --------------------------------------------------------
    # PROJECT / CONTENT SCORE / 5
    # --------------------------------------------------------

    project_score = 0

    if projects_found:

        project_score += 2

    if len(technologies_found) >= 8:

        project_score += 2

    elif len(technologies_found) >= 4:

        project_score += 1

    if len(text.split()) >= 250:

        project_score += 1

    project_score = min(
        project_score,
        5,
    )

    # --------------------------------------------------------
    # IMPACT SCORE / 3
    # --------------------------------------------------------

    if len(impact_words) >= 4:

        impact_score = 3

    elif len(impact_words) >= 2:

        impact_score = 2

    elif len(impact_words) >= 1:

        impact_score = 1

    else:

        impact_score = 0

    # --------------------------------------------------------
    # PROFESSIONAL LANGUAGE / 2
    # --------------------------------------------------------

    if len(weak_phrases) == 0:

        professional_score = 2

    elif len(weak_phrases) <= 2:

        professional_score = 1

    else:

        professional_score = 0

    # --------------------------------------------------------
    # TOTAL CONTENT SCORE
    # --------------------------------------------------------

    content_score = (
        action_score
        + quantity_score
        + project_score
        + impact_score
        + professional_score
    )

    content_score = min(
        content_score,
        20,
    )

    # --------------------------------------------------------
    # CONTENT SUGGESTIONS
    # --------------------------------------------------------

    content_suggestions = []

    if action_score < 4:

        content_suggestions.append(
            "Use stronger action-oriented verbs such as "
            "developed, implemented, designed, analyzed, "
            "optimized, and automated."
        )

    if quantity_score < 4:

        content_suggestions.append(
            "Add measurable results such as accuracy, "
            "percentage improvement, dataset size, "
            "processing time, or performance metrics."
        )

    if project_score < 4:

        content_suggestions.append(
            "Strengthen project descriptions by clearly "
            "mentioning the technology used, task performed, "
            "and resulting outcome."
        )

    if impact_score < 2:

        content_suggestions.append(
            "Explain the impact of your work using measurable "
            "results such as improved accuracy, efficiency, "
            "performance, or reduced processing time."
        )

    if not content_suggestions:

        content_suggestions.append(
            "Your resume demonstrates strong and "
            "well-structured content."
        )

    return {
        "content_score": content_score,

        "action_verbs": action_verbs,

        "action_score": action_score,

        "quantifiable_achievements":
            quantifiable_count,

        "quantity_score":
            quantity_score,

        "project_score":
            project_score,

        "impact_words":
            impact_words,

        "impact_score":
            impact_score,

        "weak_phrases":
            weak_phrases,

        "professional_score":
            professional_score,

        "content_suggestions":
            content_suggestions,
    }


# ============================================================
# MAIN RESUME ANALYZER
# ============================================================

def analyze_resume(text, job_role):

    text = text or ""

    text_lower = text.lower()

    # ========================================================
    # SKILLS
    # ========================================================

    detected_skills = count_keyword_occurrences(
        text_lower,
        GENERAL_SKILLS,
    )

    # ========================================================
    # JOB KEYWORDS
    # ========================================================

    role_keywords = JOB_ROLE_KEYWORDS.get(
        job_role,
        [],
    )

    matched_keywords = count_keyword_occurrences(
        text_lower,
        role_keywords,
    )

    missing_keywords = [
        keyword
        for keyword in role_keywords
        if keyword not in matched_keywords
    ]

    # ========================================================
    # SECTIONS
    # ========================================================

    sections = detect_sections(text)

    # ========================================================
    # CONTACT
    # ========================================================

    email_found = bool(
        re.search(
            r"[\w\.-]+@[\w\.-]+\.\w+",
            text,
        )
    )

    phone_found = bool(
        re.search(
            r"(?:\+91[\s-]?)?[6-9]\d{9}",
            text,
        )
    )

    # ========================================================
    # WORD COUNT
    # ========================================================

    word_count = len(
        text.split()
    )

    if word_count < 200:

        length_status = "Too Short"

    elif word_count <= 800:

        length_status = "Good"

    else:

        length_status = "Too Long"

    # ========================================================
    # CONTENT QUALITY
    # ========================================================

    content = analyze_content_quality(
        text
    )

    # ========================================================
    # FORMATTING SCORE
    # ========================================================

    formatting_score = 0

    if 200 <= word_count <= 800:

        formatting_score += 10

    elif 150 <= word_count <= 1000:

        formatting_score += 7

    else:

        formatting_score += 3

    if email_found:

        formatting_score += 5

    if phone_found:

        formatting_score += 5

    formatting_score = min(
        formatting_score,
        20,
    )

    # ========================================================
    # ATS SCORE
    # ========================================================

    ats_score = 0

    # Contact information = 20
    if email_found:

        ats_score += 10

    if phone_found:

        ats_score += 10

    # Resume sections = 30

    section_count = sum(
        sections.values()
    )

    ats_score += min(
        section_count * 5,
        30,
    )

    # Technical skills = 20

    if len(detected_skills) >= 10:

        ats_score += 20

    elif len(detected_skills) >= 7:

        ats_score += 17

    elif len(detected_skills) >= 5:

        ats_score += 14

    elif len(detected_skills) >= 3:

        ats_score += 10

    elif len(detected_skills) >= 1:

        ats_score += 5

    # Job keywords = 20

    if role_keywords:

        keyword_ratio = (
            len(matched_keywords)
            / len(role_keywords)
        )

        ats_score += round(
            keyword_ratio * 20
        )

    # Content quality = 10

    ats_score += round(
        content["content_score"]
        / 20
        * 10
    )

    ats_score = min(
        ats_score,
        100,
    )

    # ========================================================
    # STRENGTHS
    # ========================================================

    strengths = []

    if len(detected_skills) >= 5:

        strengths.append(
            "Good range of technical skills detected."
        )

    if len(matched_keywords) >= 5:

        strengths.append(
            f"Strong keyword match for the "
            f"{job_role} role."
        )

    if all(sections.values()):

        strengths.append(
            "All major resume sections are present."
        )

    if email_found and phone_found:

        strengths.append(
            "Contact information is clearly provided."
        )

    if content["quantifiable_achievements"] >= 5:

        strengths.append(
            "Resume contains measurable information."
        )

    if content["action_score"] >= 4:

        strengths.append(
            "Resume uses strong action-oriented language."
        )

    if content["impact_score"] >= 2:

        strengths.append(
            "Resume communicates measurable impact."
        )

    if length_status == "Good":

        strengths.append(
            "Resume length is within a reasonable range."
        )

    # ========================================================
    # SUGGESTIONS
    # ========================================================

    suggestions = []

    if missing_keywords:

        suggestions.append(
            "Consider adding relevant keywords "
            f"for the {job_role} role: "
            + ", ".join(
                missing_keywords[:5]
            )
        )

    if length_status == "Too Short":

        suggestions.append(
            "Your resume appears short. Add relevant "
            "projects, experience, achievements, "
            "or details."
        )

    elif length_status == "Too Long":

        suggestions.append(
            "Your resume may be too long. Remove "
            "unnecessary or repetitive information."
        )

    suggestions.extend(
        content["content_suggestions"]
    )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "ats_score":
            ats_score,

        "job_role":
            job_role,

        "skills":
            detected_skills,

        "matched_keywords":
            matched_keywords,

        "missing_keywords":
            missing_keywords,

        "sections":
            sections,

        "email_found":
            email_found,

        "phone_found":
            phone_found,

        "word_count":
            word_count,

        "length_status":
            length_status,

        "content_score":
            content["content_score"],

        "action_verbs":
            content["action_verbs"],

        "action_score":
            content["action_score"],

        "quantifiable_achievements":
            content["quantifiable_achievements"],

        "quantity_score":
            content["quantity_score"],

        "project_score":
            content["project_score"],

        "impact_words":
            content["impact_words"],

        "impact_score":
            content["impact_score"],

        "weak_phrases":
            content["weak_phrases"],

        "professional_score":
            content["professional_score"],

        "content_suggestions":
            content["content_suggestions"],

        "formatting_score":
            formatting_score,

        "strengths":
            strengths,

        "suggestions":
            suggestions,
    }
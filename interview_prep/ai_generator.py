import json
import re
import requests


# =========================================================
# OLLAMA CONFIGURATION
# =========================================================

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

OLLAMA_MODEL = "gemma3:4b"


# =========================================================
# GENERATE INTERVIEW QUESTIONS
# =========================================================

def generate_interview_questions(
    resume_text,
    job_role,
    category,
    question_count
):
    """
    Generate personalized interview questions using Ollama.

    Questions are generated dynamically from the uploaded
    resume rather than from hardcoded technologies.

    Returns:

    [
        {
            "question": "Question text",
            "difficulty": "Easy"
        },
        ...
    ]
    """

    # =====================================================
    # QUESTION COUNT
    # =====================================================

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
    # RESUME VALIDATION
    # =====================================================

    if not resume_text:

        print(
            "WARNING: No resume text was received."
        )

        resume_text = (
            "No resume text was available."
        )


    # -----------------------------------------------------
    # Limit extremely large resumes
    # -----------------------------------------------------

    resume_text = resume_text[:15000]


    # =====================================================
    # PROMPT
    # =====================================================

    prompt = f"""
You are an expert professional interviewer.

Your task is to generate personalized interview questions
for a candidate based STRICTLY on the candidate's resume.

=========================================================
TARGET JOB ROLE
=========================================================

{job_role}


=========================================================
INTERVIEW CATEGORY
=========================================================

{category}


=========================================================
CANDIDATE RESUME
=========================================================

{resume_text}


=========================================================
MOST IMPORTANT INSTRUCTION
=========================================================

You MUST carefully read the candidate resume before
generating the questions.

The questions MUST be personalized using information
that actually appears in the resume.

Use specific information from the resume such as:

- Project names
- Project descriptions
- Technologies
- Programming languages
- Frameworks
- Databases
- Machine learning techniques
- Data science techniques
- Education
- Certifications
- Internships
- Work experience
- Achievements
- Technical skills

Do NOT simply generate generic interview questions.


=========================================================
RESUME-BASED QUESTION REQUIREMENT
=========================================================

At least 80 percent of the questions MUST directly
reference a specific skill, project, technology,
experience, certification, education detail, or other
specific information found in the resume.

For example, if the resume contains:

"Crop Yield Prediction using Scikit-learn"

a good question would be:

"How did you use Scikit-learn in your Crop Yield Prediction
project, and which approach did you use to evaluate the
model?"

A generic question such as:

"What is machine learning?"

is NOT sufficiently personalized.

If the resume contains:

"AI-Powered Interview Preparation Platform using Django"

a good question would be:

"How did you use Django to implement your AI-Powered
Interview Preparation Platform?"

A generic question such as:

"What is Django?"

is NOT sufficiently personalized.


=========================================================
IMPORTANT
=========================================================

Do NOT invent information.

Only mention technologies, projects, tools, frameworks,
databases, programming languages, certifications,
education, or experience that actually appear in the
candidate resume.

Do NOT assume that the candidate knows a technology just
because it is commonly used for the target job role.


=========================================================
TARGET JOB ROLE
=========================================================

The questions should also be relevant to:

{job_role}

However, the resume is the PRIMARY source of
personalization.

If a technology is required for the job role but does NOT
appear in the resume, do not pretend that the candidate
has experience with it.


=========================================================
INTERVIEW CATEGORY
=========================================================

Follow the selected interview category:

Technical:
Focus on technical skills, projects, technologies,
programming, databases, machine learning, algorithms,
and implementation details found in the resume.

HR:
Focus on the candidate's education, experience,
achievements, career goals, teamwork, strengths,
weaknesses, and experiences mentioned in the resume.

Resume:
Focus heavily on projects, skills, education,
certifications, internships, achievements, and experience
explicitly mentioned in the resume.

Situational:
Create realistic situations related to the candidate's
actual technical skills, projects, education, or experience.

Mixed:
Create a balanced mixture of technical, resume-based,
HR, and situational questions using the resume.


=========================================================
QUESTION COUNT
=========================================================

Generate EXACTLY {question_count} questions.

Do not generate fewer questions.

Do not generate more questions.


=========================================================
DIFFICULTY
=========================================================

Use a mixture of:

Easy
Medium
Hard

The difficulty should be appropriate for the candidate's
target job role.


=========================================================
QUESTION QUALITY
=========================================================

Every question must:

1. Be meaningful.
2. Be specific.
3. Be relevant to the target job role.
4. Be based on the actual resume whenever possible.
5. Avoid unnecessary repetition.
6. Be suitable for a real interview.
7. Be concise.
8. Avoid inventing candidate information.


=========================================================
DO NOT GENERATE GENERIC QUESTIONS
=========================================================

Avoid questions such as:

"What is Python?"

"What is machine learning?"

"What is Django?"

"What is a database?"

"What is HTML?"

"What is CSS?"

unless the question is specifically connected to how the
candidate used that technology in a project or experience
listed in the resume.


=========================================================
BETTER QUESTION STYLE
=========================================================

Instead of:

"What is Python?"

Use:

"How did you use Python in the project mentioned in your
resume, and why was Python suitable for that project?"

Instead of:

"What is Django?"

Use:

"How did you use Django in your project, and what role did
it play in the application's implementation?"

Instead of:

"What is machine learning?"

Use:

"How did you apply machine learning in the project listed
on your resume, and how did you evaluate the model?"


=========================================================
PROJECT QUESTIONS
=========================================================

If projects are present in the resume, prioritize them.

Ask about:

- Why the project was created
- Candidate's contribution
- Technologies used
- Implementation
- Architecture
- Algorithms
- Data processing
- Challenges
- Solutions
- Results
- Limitations
- Possible improvements


=========================================================
SKILL QUESTIONS
=========================================================

If specific technologies appear in the resume, ask how
the candidate actually used them.

Do not assume experience that is not stated.


=========================================================
VALIDATION BEFORE RESPONSE
=========================================================

Before returning the questions, check every question.

Reject a question if:

- It invents a project.
- It invents a technology.
- It invents work experience.
- It invents a certification.
- It invents education.
- It is completely generic when resume information was
  available.
- It uses placeholders.
- It is duplicated.
- It is unrelated to the candidate's resume.


=========================================================
OUTPUT FORMAT
=========================================================

Return ONLY a valid JSON array.

Do NOT return Markdown.

Do NOT use ```json.

Do NOT write explanations.

Do NOT write anything before the JSON.

Do NOT write anything after the JSON.

Use exactly this structure:

[
    {{
        "question": "How did you use Python in your project?",
        "difficulty": "Medium"
    }},
    {{
        "question": "How did you implement the project using Django?",
        "difficulty": "Hard"
    }}
]

The number of objects MUST be exactly {question_count}.
"""


    # =====================================================
    # CALL OLLAMA
    # =====================================================

    try:

        print(
            "\n========== SENDING RESUME TO OLLAMA =========="
        )

        print(
            f"Resume characters: {len(resume_text)}"
        )

        print(
            f"Job role: {job_role}"
        )

        print(
            f"Category: {category}"
        )

        print(
            f"Question count: {question_count}"
        )

        print(
            "===============================================\n"
        )


        response = requests.post(

            OLLAMA_URL,

            json={

                "model":
                    OLLAMA_MODEL,

                "prompt":
                    prompt,

                "stream":
                    False,

                "options": {

                    "temperature":
                        0.3

                }

            },

            timeout=180
        )


        response.raise_for_status()


        data = response.json()


        result = data.get(
            "response",
            ""
        ).strip()


        # =================================================
        # DISPLAY RAW RESPONSE
        # =================================================

        print(
            "\n========== OLLAMA RAW RESPONSE =========="
        )

        print(result)

        print(
            "==========================================\n"
        )


        # =================================================
        # EMPTY RESPONSE
        # =================================================

        if not result:

            print(
                "ERROR: Ollama returned an empty response."
            )

            return []


        # =================================================
        # REMOVE MARKDOWN CODE FENCES
        # =================================================

        result = result.replace(
            "```json",
            ""
        )

        result = result.replace(
            "```",
            ""
        )

        result = result.strip()


        # =================================================
        # PARSE JSON
        # =================================================

        try:

            parsed = json.loads(
                result
            )

        except json.JSONDecodeError:

            print(
                "Direct JSON parsing failed."
            )

            print(
                "Trying to extract JSON array..."
            )


            # -------------------------------------------------
            # CORRECT JSON ARRAY REGEX
            # -------------------------------------------------

            match = re.search(
                r"\[[\s\S]*\]",
                result
            )


            if not match:

                print(
                    "ERROR: No JSON array found."
                )

                return []


            json_text = match.group(0)


            try:

                parsed = json.loads(
                    json_text
                )

            except json.JSONDecodeError as error:

                print(
                    f"ERROR parsing JSON: {error}"
                )

                return []


        # =====================================================
        # NORMALIZE DICTIONARY
        # =====================================================

        if isinstance(
            parsed,
            dict
        ):

            if "questions" in parsed:

                parsed = parsed[
                    "questions"
                ]

            else:

                parsed = [
                    parsed
                ]


        # =====================================================
        # VERIFY LIST
        # =====================================================

        if not isinstance(
            parsed,
            list
        ):

            print(
                "ERROR: Ollama response is not a list."
            )

            return []


        # =====================================================
        # CLEAN QUESTIONS
        # =====================================================

        questions = []


        for item in parsed:

            if not isinstance(
                item,
                dict
            ):

                continue


            question = str(

                item.get(
                    "question",
                    ""
                )

            ).strip()


            difficulty = str(

                item.get(
                    "difficulty",
                    "Medium"
                )

            ).strip().capitalize()


            if not question:

                continue


            # -------------------------------------------------
            # VALID DIFFICULTY
            # -------------------------------------------------

            if difficulty not in [

                "Easy",
                "Medium",
                "Hard"

            ]:

                difficulty = "Medium"


            # -------------------------------------------------
            # PLACEHOLDER CHECK
            # -------------------------------------------------

            forbidden_phrases = [

                "project x",
                "project y",
                "project z",

                "your project",
                "this project",

                "your technology",
                "this technology",

                "your framework",
                "this framework",

                "your tool",
                "this tool",

                "[project]",
                "[technology]",
                "[framework]",
                "[tool]",

            ]


            lower_question = (
                question.lower()
            )


            if any(

                phrase in lower_question

                for phrase in forbidden_phrases

            ):

                print(
                    "Rejected placeholder question:"
                )

                print(
                    question
                )

                continue


            # -------------------------------------------------
            # ADD QUESTION
            # -------------------------------------------------

            questions.append({

                "question":
                    question,

                "difficulty":
                    difficulty

            })


        # =====================================================
        # REMOVE DUPLICATES
        # =====================================================

        unique_questions = []

        seen = set()


        for item in questions:

            question_text = (

                item["question"]
                .lower()
                .strip()

            )


            if question_text not in seen:

                seen.add(
                    question_text
                )

                unique_questions.append(
                    item
                )


        questions = unique_questions


        # =====================================================
        # LIMIT COUNT
        # =====================================================

        questions = questions[
            :question_count
        ]


        # =====================================================
        # RESULT
        # =====================================================

        print(
            f"Successfully generated "
            f"{len(questions)} personalized questions."
        )


        return questions


    # =====================================================
    # OLLAMA CONNECTION ERROR
    # =====================================================

    except requests.exceptions.ConnectionError:

        print(
            "ERROR: Ollama is not running."
        )

        return []


    # =====================================================
    # TIMEOUT
    # =====================================================

    except requests.exceptions.Timeout:

        print(
            "ERROR: Ollama took too long to respond."
        )

        return []


    # =====================================================
    # REQUEST ERROR
    # =====================================================

    except requests.exceptions.RequestException as error:

        print(
            f"ERROR communicating with Ollama: {error}"
        )

        return []


    # =====================================================
    # OTHER ERROR
    # =====================================================

    except Exception as error:

        print(
            f"Unexpected error generating questions: {error}"
        )

        return []
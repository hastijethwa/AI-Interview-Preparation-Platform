import json
import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma3:4b"


def evaluate_interview_answers(
    interview_data,
    job_role
):
    """
    Evaluate candidate answers using Ollama.

    Returns:
        {
            "overall_score": ...,
            "overall_feedback": ...,
            "strengths": [...],
            "improvements": [...],
            "evaluations": [...]
        }
    """

    # --------------------------------------------------
    # PREPARE INTERVIEW DATA
    # --------------------------------------------------

    formatted_interview = ""

    for index, item in enumerate(interview_data, start=1):

        question = item.get("question", "").strip()
        answer = item.get("answer", "").strip()

        formatted_interview += f"""
Question {index}:
{question}

Candidate Answer:
{answer}

"""


    # --------------------------------------------------
    # AI PROMPT
    # --------------------------------------------------

    prompt = f"""
You are an expert professional technical interviewer.

Evaluate the following interview answers for a candidate
applying for the role of:

{job_role}

INTERVIEW RESPONSES:

{formatted_interview}

IMPORTANT REQUIREMENTS:

1. Evaluate EVERY question.
2. Give each answer a score from 0 to 10.
3. Do not skip any question.
4. Evaluate technical correctness, relevance,
   clarity and completeness.
5. Do not invent information about the candidate.
6. Give concise and useful feedback.
7. Identify strengths across the interview.
8. Identify areas that need improvement.
9. Calculate an overall score out of 100.
10. Return ONLY valid JSON.
11. Do NOT include Markdown.
12. Do NOT include explanations outside the JSON.

Return EXACTLY this structure:

{{
    "overall_score": 75,
    "overall_feedback": "Overall feedback here",

    "strengths": [
        "Strength 1",
        "Strength 2"
    ],

    "improvements": [
        "Improvement 1",
        "Improvement 2"
    ],

    "evaluations": [
        {{
            "question_number": 1,
            "score": 8,
            "feedback": "Feedback for question 1"
        }},
        {{
            "question_number": 2,
            "score": 7,
            "feedback": "Feedback for question 2"
        }}
    ]
}}

Make sure the number of objects inside
"evaluations" is exactly equal to the number of questions.
"""


    # --------------------------------------------------
    # CALL OLLAMA
    # --------------------------------------------------

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "format": "json",
                "options": {
                    "temperature": 0.3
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

        if not result:
            return None


        # --------------------------------------------------
        # PARSE JSON
        # --------------------------------------------------

        try:

            evaluation = json.loads(result)

        except json.JSONDecodeError:

            print(
                "ERROR: Ollama returned invalid JSON."
            )

            return None


        # --------------------------------------------------
        # BASIC VALIDATION
        # --------------------------------------------------

        if not isinstance(evaluation, dict):
            return None


        if "evaluations" not in evaluation:
            evaluation["evaluations"] = []


        if "strengths" not in evaluation:
            evaluation["strengths"] = []


        if "improvements" not in evaluation:
            evaluation["improvements"] = []


        if "overall_feedback" not in evaluation:
            evaluation["overall_feedback"] = (
                "Interview evaluation completed."
            )


        if "overall_score" not in evaluation:
            evaluation["overall_score"] = 0


        # --------------------------------------------------
        # NORMALIZE QUESTION EVALUATIONS
        # --------------------------------------------------

        normalized_evaluations = []

        for item in evaluation["evaluations"]:

            if not isinstance(item, dict):
                continue

            question_number = item.get(
                "question_number",
                len(normalized_evaluations) + 1
            )

            score = item.get(
                "score",
                0
            )

            feedback = item.get(
                "feedback",
                ""
            )

            try:
                score = float(score)
            except (ValueError, TypeError):
                score = 0

            score = max(
                0,
                min(score, 10)
            )

            normalized_evaluations.append({
                "question_number": question_number,
                "score": score,
                "feedback": str(feedback).strip()
            })


        evaluation["evaluations"] = normalized_evaluations


        # --------------------------------------------------
        # NORMALIZE OVERALL SCORE
        # --------------------------------------------------

        try:
            overall_score = float(
                evaluation["overall_score"]
            )
        except (ValueError, TypeError):
            overall_score = 0

        overall_score = max(
            0,
            min(overall_score, 100)
        )

        evaluation["overall_score"] = overall_score


        return evaluation


    # --------------------------------------------------
    # ERROR HANDLING
    # --------------------------------------------------

    except requests.exceptions.ConnectionError:

        print(
            "ERROR: Ollama is not running."
        )

        return None


    except requests.exceptions.Timeout:

        print(
            "ERROR: Ollama evaluation timed out."
        )

        return None


    except requests.exceptions.RequestException as error:

        print(
            f"ERROR communicating with Ollama: {error}"
        )

        return None


    except Exception as error:

        print(
            f"Unexpected evaluation error: {error}"
        )

        return None
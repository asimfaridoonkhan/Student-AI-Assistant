from llm_service import generate_response


def generate_exam(
    text,
    number_of_questions=10,
    difficulty="medium",
    question_types=None
):

    if not text.strip():
        raise ValueError("Lecture text cannot be empty.")

    if number_of_questions < 1:
        raise ValueError("Number of questions must be positive.")

    if difficulty not in ["easy", "medium", "hard"]:
        raise ValueError("Invalid difficulty level.")

    available_types = {
        "mcq": "multiple-choice",
        "short": "short-answer",
        "long": "long-answer",
        "true_false": "true/false",
    }
    if question_types is None:
        question_types = ["mcq", "short"]
    if not question_types:
        raise ValueError("Select at least one question type.")

    invalid_types = [
        question_type
        for question_type in question_types
        if question_type not in available_types
    ]
    if invalid_types:
        raise ValueError(
            "Invalid question type(s): " + ", ".join(invalid_types)
        )

    requested_types = "\n".join(
        f"- {available_types[question_type]}"
        for question_type in question_types
    )

    system_prompt = f"""
    You are a university examination question generator.

    Generate exactly {number_of_questions} questions based on the provided lecture material.

    Difficulty level: {difficulty}

    Use only these selected question types:
    {requested_types}
    Distribute the questions as evenly as possible across the selected types.

    Format the output using these exact headings:
    ## Questions
    ## Answer Key

    Number every question and label its type. Include answer choices for multiple-choice questions.
    Put all answers and brief explanations under the Answer Key heading only.

    Only use information supported by the lecture material.
    """

    return generate_response(
        prompt=text,
        system_prompt=system_prompt
    )
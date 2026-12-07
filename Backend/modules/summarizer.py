from llm_service import generate_response


def summarize_text(text, length="medium", style="bullet"):

    if not text.strip():
        raise ValueError("Lecture text cannot be empty.")

    length_instructions = {
        "short": "Keep it to 3-5 concise sentences or bullet points.",
        "medium": "Provide a balanced summary with the main ideas and key details.",
        "detailed": "Explain all major ideas, definitions, and important supporting details.",
    }
    style_instructions = {
        "bullet": "Format the summary as clear bullet points.",
        "paragraph": "Format the summary as organized paragraphs with headings where useful.",
    }
    if length not in length_instructions:
        raise ValueError("Summary length must be short, medium, or detailed.")
    if style not in style_instructions:
        raise ValueError("Summary style must be bullet or paragraph.")

    system_prompt = f"""
    You are an academic lecture summarization assistant.

    Summarize the provided lecture in a clear and organized way.

    Requested length: {length_instructions[length]}
    Requested style: {style_instructions[style]}

    Use simple language while preserving important information.
    """

    return generate_response(
        prompt=text,
        system_prompt=system_prompt
    )
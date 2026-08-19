from openai import AzureOpenAI
import os
from typing import List





def sentiment_prompt_builder(comments: List[str]) -> str:
    """
    Given a list of comments (manager, peer, or otherwise), build a prompt
    that asks the LLM to determine the sentiment of the comments.
    """
    formatted_comments = "\n".join(f'  {i+1}. "{c}"' for i, c in enumerate(comments))

    prompt = (
        f"You are analyzing the sentiment of the following comments:\n\n"
        f"{formatted_comments}\n\n"
        f"Classify the overall sentiment as one of: \"positive\", "
        f"\"negative\" or \"neutral\".\n\n"
        f"Base your classification only on what is written in the comments. "
        f"Score the sentiment on a scale from 0 to 100, where 0 is extremely negative, 100 is extremely positive.\n\n"
        f"Also provide a description of the communication tone of the comments, "
        f"and a confidence score for your classification on a scale from 0 to 100.\n\n"
        f"Do not invent context or assume information that isn't present.\n\n"
        f"Return the result in the following JSON format only, with no "
        f"extra text:\n"
        f"""{{
    "sentiment": "<positive|negative|neutral>",
    "Score": "<score between 0 and 100>",
    "communication-Tone": "<brief description of the tone of the comments>",
    "Ai-Confidence": "<confidence score between 0 and 100>"
}}"""
    )

    return prompt







def prompt_builder2(performance_score, skills_score):
    """
    Given a performance evaluation score and quadrant, generate a reason why the person belongs to this category.
    """
    prompt = (
    f"A person received a performance score of {performance_score} and a skills score of {skills_score}. "
    f"Based on these scores, act like a Human Resource professional and evaluate the person's placement in a 9-box grid. "
    f"Assign the person to the appropriate quadrant (1 to 9), and explain your reasoning in detail. "
    f"\n\nReturn the result in the following JSON format:\n"
    f"""{{
    "performance_score": {performance_score},
    "skills_score": {skills_score},
    "quadrant": <quadrant_number>,
    "quadrant_label": "<e.g., High Potential / High Performance>",
    "reason": "<detailed explanation>"
    }}"""
)

    return prompt



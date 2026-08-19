import os
from typing import List

from dotenv import load_dotenv

try:
    from .llm_client import create_llm
    from .prompt import sentiment_prompt_builder
except ImportError:  # pragma: no cover - supports script execution
    from llm_client import create_llm
    from prompt import sentiment_prompt_builder


load_dotenv()

api_version = os.getenv("api_version")
endpoint = os.getenv("endpoint")
subscription_key = os.getenv("subscription_key")


def Sentiment_analysis(comment: List[str]):
    """
    Given comments from manager and peers.
    """
    llm = create_llm()
    prompt = sentiment_prompt_builder(comment)

    response = llm.invoke(
        input=[
            {"role": "system", "content": "You are an HR assistant that helps to classify comments into sentiments."},
            {"role": "user", "content": prompt},
        ]
    )

    return response.content
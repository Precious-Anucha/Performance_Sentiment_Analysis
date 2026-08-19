import os

from dotenv import load_dotenv

load_dotenv()

api_version = os.getenv("api_version")
endpoint = os.getenv("endpoint")
subscription_key = os.getenv("subscription_key")
deployment = os.getenv("deployment") or "gpt-4o"


def create_llm():
    """
    Create the OpenAI client chat LLM instance.
    """
    try:
        from langchain_openai import AzureChatOpenAI
    except ImportError as exc:
        raise ImportError(
            "langchain-openai is required to create the Azure chat client. "
            "Install the app dependencies with 'pip install -r requirements.txt'."
        ) from exc

    return AzureChatOpenAI(
        azure_deployment=deployment,
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=subscription_key,
        temperature=0,
        max_tokens=512,
    )
import os

from dotenv import load_dotenv
from tavily import TavilyClient


# Load variables from the .env file
load_dotenv()


def search_web(claim: str) -> list:
    """
    Search the web using Tavily and return useful result details.
    """

    try:
        import streamlit as st

        api_key = os.getenv(
            "TAVILY_API_KEY"
        )

        if not api_key:
            api_key = st.secrets.get(
                "TAVILY_API_KEY"
            )

    except Exception:

        api_key = os.getenv(
            "TAVILY_API_KEY"
        )

    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY was not found. "
            "Please check the .env file."
        )

    client = TavilyClient(api_key=api_key)

    response = client.search(
        query=claim,
        search_depth="advanced",
        max_results=5,
        include_answer=True
    )

    cleaned_results = []

    for result in response.get("results", []):

        cleaned_results.append(
            {
                "title": result.get("title", "No title"),
                "url": result.get("url", ""),
                "content": result.get("content", "")
            }
        )

    return cleaned_results
import os

import streamlit as st

from dotenv import load_dotenv
from tavily import TavilyClient


# Load variables from the local .env file
load_dotenv()


def get_tavily_api_key():
    """
    Get the Tavily API key.

    First checks Streamlit Secrets.
    If it is not available, checks the local .env file.
    """

    # Streamlit Cloud Secrets
    try:

        api_key = st.secrets.get(
            "TAVILY_API_KEY"
        )

        if api_key:

            return api_key

    except Exception:

        pass

    # Local .env file
    api_key = os.getenv(
        "TAVILY_API_KEY"
    )

    return api_key


def search_web(claim: str) -> list:
    """
    Search the web using Tavily and return
    useful result details.
    """

    api_key = get_tavily_api_key()

    if not api_key:

        raise ValueError(
            "TAVILY_API_KEY was not found. "
            "Please check Streamlit Secrets "
            "or the local .env file."
        )

    client = TavilyClient(
        api_key=api_key
    )

    response = client.search(
        query=claim,
        search_depth="advanced",
        max_results=5,
        include_answer=True
    )

    cleaned_results = []

    for result in response.get(
        "results",
        []
    ):

        cleaned_results.append(
            {
                "title": result.get(
                    "title",
                    "No title"
                ),

                "url": result.get(
                    "url",
                    ""
                ),

                "content": result.get(
                    "content",
                    ""
                )
            }
        )

    return cleaned_results
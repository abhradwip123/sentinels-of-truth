import json
import os

from dotenv import load_dotenv
from google import genai

from tools.search_tool import search_web


# Load API keys from the .env file
load_dotenv()


def investigate_claim(state: dict) -> dict:
    """
    Agent Alpha:
    Searches the web and prepares a verification report.
    """

    claim = state.get("claim", "").strip()

    if not claim:
        return {
            "verification_status": "ERROR",
            "confidence": 0.0,
            "reasoning": "No claim was provided.",
            "sources": []
        }

    # Step 1: Search the web
    search_results = search_web(claim)

    # Step 2: Prepare search information for Gemini
    evidence_text = ""

    for index, result in enumerate(search_results, start=1):

        evidence_text += f"""
SOURCE {index}

Title: {result.get("title", "")}

URL: {result.get("url", "")}

Content:
{result.get("content", "")}

----------------------------------------
"""

    # Step 3: Get the Gemini API key
    try:
        import streamlit as st

        api_key = os.getenv(
            "GEMINI_API_KEY"
        )

        if not api_key:
            api_key = st.secrets.get(
                "GEMINI_API_KEY"
            )

    except Exception:

        api_key = os.getenv(
            "GEMINI_API_KEY"
        )

    if not api_key:
        return {
            "search_results": search_results,
            "verification_status": "ERROR",
            "confidence": 0.0,
            "reasoning": "GEMINI_API_KEY was not found in the .env file.",
            "sources": []
        }

    # Step 4: Create Gemini client
    client = genai.Client(api_key=api_key)

    # Step 5: Give the claim and evidence to Gemini
    prompt = f"""
You are Agent Alpha, an investigator in a fact-checking system.

Your task is to examine a claim using the web-search evidence provided.

Claim:
{claim}

Search evidence:
{evidence_text}

Rules:

1. Use only the provided search evidence.

2. Do not invent facts.

3. Choose exactly one status:
   VERIFIED
   FALSE
   UNCERTAIN

4. VERIFIED means the available evidence strongly supports the claim.

5. FALSE means the available evidence strongly disproves the claim.

6. UNCERTAIN means the evidence is insufficient, unclear, or conflicting.

7. Give a confidence score between 0 and 1.

8. Explain the decision in simple language.

9. Return only valid JSON in this format:

{{
    "verification_status": "VERIFIED",
    "confidence": 0.90,
    "reasoning": "Short explanation"
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    response_text = response.text.strip()

    # Remove markdown code fences if Gemini returns them
    if response_text.startswith("```"):

        response_text = response_text.replace(
            "```json", ""
        )

        response_text = response_text.replace(
            "```", ""
        )

        response_text = response_text.strip()

    # Step 6: Convert Gemini JSON text into a Python dictionary
    try:

        analysis = json.loads(response_text)

    except json.JSONDecodeError:

        analysis = {
            "verification_status": "UNCERTAIN",
            "confidence": 0.0,
            "reasoning": (
                "The verification model returned an "
                "invalid response."
            )
        }

    # Step 7: Prepare source information
    sources = []

    for result in search_results:

        sources.append(
            {
                "title": result.get("title", "No title"),
                "url": result.get("url", "")
            }
        )

    # Step 8: Return the updated state
    return {
        "search_results": search_results,
        "verification_status": analysis.get(
            "verification_status",
            "UNCERTAIN"
        ),
        "confidence": float(
            analysis.get("confidence", 0.0)
        ),
        "reasoning": analysis.get(
            "reasoning",
            "No reasoning was returned."
        ),
        "sources": sources
    }
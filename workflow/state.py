from typing import TypedDict


class VerificationState(
    TypedDict,
    total=False
):

    # Claim entered by the user
    claim: str

    # Agent Alpha result
    verification_status: str

    confidence: float

    reasoning: str

    sources: list

    # Agent Beta database result
    database_action: str

    database_message: str

    # Similar claim information
    similar_claim: str

    similarity_distance: float

    # Contradiction information
    conflicting_claim: str

    conflict_reason: str
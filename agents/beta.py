import uuid

from tools.database_tool import (
    find_exact_claim,
    find_possible_conflict,
    insert_verified_fact
)

from tools.vector_tool import (
    add_claim,
    get_best_similar_claim
)


# Lower distance means the claims
# have more similar meanings.
SIMILARITY_THRESHOLD = 0.55


def archive_report(state: dict) -> dict:
    """
    Agent Beta checks the verification
    report and manages the database.
    """

    claim = state.get(
        "claim",
        ""
    ).strip()

    status = state.get(
        "verification_status",
        "UNCERTAIN"
    ).upper()

    confidence = state.get(
        "confidence",
        0.0
    )

    reasoning = state.get(
        "reasoning",
        ""
    )

    sources = state.get(
        "sources",
        []
    )

    # Rule 1:
    # Do not store false claims.
    if status == "FALSE":

        return {
            "database_action": "NOT_INSERTED",

            "database_message": (
                "The claim was found to be false, "
                "so it was not added to the "
                "Ground Truth database."
            )
        }

    # Rule 2:
    # Send uncertain claims for review.
    if status == "UNCERTAIN":

        return {
            "database_action": "FLAGGED",

            "database_message": (
                "The available evidence is "
                "insufficient or conflicting. "
                "Human review is required."
            )
        }

    # Rule 3:
    # Only verified claims can be stored.
    if status != "VERIFIED":

        return {
            "database_action": "ERROR",

            "database_message": (
                "The verification status "
                "is invalid."
            )
        }

    # Rule 4:
    # Check for an exact duplicate
    # in SQLite.
    existing_record = find_exact_claim(
        claim
    )

    if existing_record:

        return {
            "database_action": "DISCARDED",

            "database_message": (
                "This exact claim already "
                "exists in the Ground Truth "
                "database."
            )
        }

    # Rule 5:
    # Check for a semantically similar
    # claim in ChromaDB.
    similar_claim = get_best_similar_claim(
        claim
    )

    if similar_claim:

        distance = similar_claim[
            "distance"
        ]

        if distance <= SIMILARITY_THRESHOLD:

            return {
                "database_action": "DISCARDED",

                "database_message": (
                    "A semantically similar "
                    "verified claim already "
                    "exists in the database."
                ),

                "similar_claim": (
                    similar_claim["claim"]
                ),

                "similarity_distance": distance
            }

    # Rule 6:
    # Check for a possible contradiction.
    possible_conflict = (
        find_possible_conflict(
            claim
        )
    )

    if possible_conflict:

        return {
            "database_action": "HUMAN_REVIEW",

            "database_message": (
                "The claim may contradict "
                "an existing verified fact. "
                "Human review is required."
            ),

            "conflicting_claim": (
                possible_conflict["claim"]
            ),

            "conflict_reason": (
                possible_conflict["reason"]
            )
        }

    # Rule 7:
    # Store a new verified claim
    # in SQLite.
    insert_verified_fact(
        claim=claim,

        status=status,

        confidence=confidence,

        reasoning=reasoning,

        sources=sources
    )

    # Create a unique ID before
    # storing the claim in ChromaDB.
    claim_id = str(
        uuid.uuid4()
    )

    # Store the claim in ChromaDB.
    add_claim(
        claim=claim,

        claim_id=claim_id,

        status=status
    )

    # This return must be outside
    # every if block.
    return {
        "database_action": "INSERTED",

        "database_message": (
            "The claim was verified and "
            "added to both SQLite and "
            "ChromaDB."
        )
    }
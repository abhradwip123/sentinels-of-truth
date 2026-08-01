from agents.beta import archive_report

from database.database import (
    initialize_database
)


# Make sure the SQLite table exists.
initialize_database()


test_state = {
    "claim": (
        "India successfully launched "
        "the Aditya-L1 solar mission."
    ),

    "verification_status": "VERIFIED",

    "confidence": 0.94,

    "reasoning": (
        "The mission launch was confirmed "
        "by reliable official sources."
    ),

    "sources": [
        {
            "title": "ISRO",

            "url": (
                "https://www.isro.gov.in/"
            )
        }
    ]
}


result = archive_report(
    test_state
)


print(
    "\nAGENT BETA HYBRID "
    "DATABASE RESULT\n"
)


print("Action:")

print(
    result[
        "database_action"
    ]
)


print("\nMessage:")

print(
    result[
        "database_message"
    ]
)


if "similar_claim" in result:

    print(
        "\nSimilar claim:"
    )

    print(
        result[
            "similar_claim"
        ]
    )

    print(
        "\nSimilarity distance:"
    )

    print(
        result[
            "similarity_distance"
        ]
    )
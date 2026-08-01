from agents.beta import archive_report
from tools.database_tool import (
    insert_verified_fact
)


# Add an existing verified fact.
# This is the old information already
# present in the Ground Truth database.

existing_claim = (
    "The sample city has 100 schools."
)


try:

    insert_verified_fact(
        claim=existing_claim,

        status="VERIFIED",

        confidence=1.0,

        reasoning=(
            "This fact was added only "
            "for contradiction testing."
        ),

        sources=[]
    )

except Exception:

    # The fact may already exist because
    # the test was run before.
    pass


# New claim with the same subject
# but a different numerical value.

test_state = {
    "claim": (
        "The sample city has 200 schools."
    ),

    "verification_status": (
        "VERIFIED"
    ),

    "confidence": 0.95,

    "reasoning": (
        "This claim is being used "
        "to test contradiction detection."
    ),

    "sources": []
}


result = archive_report(
    test_state
)


print(
    "\nCONTRADICTION TEST\n"
)


print(
    "Database Action:"
)

print(
    result.get(
        "database_action"
    )
)


print(
    "\nMessage:"
)

print(
    result.get(
        "database_message"
    )
)


print(
    "\nConflicting Claim:"
)

print(
    result.get(
        "conflicting_claim"
    )
)


print(
    "\nConflict Reason:"
)

print(
    result.get(
        "conflict_reason"
    )
)
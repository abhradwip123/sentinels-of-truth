from workflow.graph import (
    verification_graph
)

from database.database import (
    initialize_database
)


# Make sure SQLite is ready
initialize_database()


claim = (
    "India has won the FIFA World Cup."
)


print(
    "\nSTARTING SENTINELS OF TRUTH\n"
)

print("User claim:")

print(claim)


print(
    "\nRunning Agent Alpha..."
)


final_state = verification_graph.invoke(
    {
        "claim": claim
    }
)


print(
    "\nFINAL VERIFICATION RESULT\n"
)


print("Claim:")

print(
    final_state.get(
        "claim"
    )
)


print(
    "\nVerification status:"
)

print(
    final_state.get(
        "verification_status"
    )
)


print(
    "\nConfidence:"
)

print(
    final_state.get(
        "confidence"
    )
)


print(
    "\nReasoning:"
)

print(
    final_state.get(
        "reasoning"
    )
)


print(
    "\nDatabase action:"
)

print(
    final_state.get(
        "database_action"
    )
)


print(
    "\nDatabase message:"
)

print(
    final_state.get(
        "database_message"
    )
)


print(
    "\nSources:"
)


for source in final_state.get(
    "sources",
    []
):

    print(
        "-",
        source.get(
            "title",
            "Unknown source"
        )
    )

    print(
        " ",
        source.get(
            "url",
            ""
        )
    )
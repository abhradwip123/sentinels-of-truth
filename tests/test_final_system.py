from workflow.graph import verification_graph
import time


def test_claim(claim):

    print("\n" + "=" * 65)

    print("TEST CLAIM")

    print("=" * 65)

    print(claim)

    print("\nRunning Agent Alpha...")

    final_state = verification_graph.invoke(
        {
            "claim": claim
        }
    )

    print("\nFINAL RESULT")

    print(
        "Verification Status:",
        final_state.get(
            "verification_status"
        )
    )

    print(
        "Confidence:",
        final_state.get(
            "confidence"
        )
    )

    print(
        "Database Action:",
        final_state.get(
            "database_action"
        )
    )

    print(
        "Database Message:",
        final_state.get(
            "database_message"
        )
    )

    print("\nAgent Alpha Reasoning:")

    print(
        final_state.get(
            "reasoning"
        )
    )

    print("\nSources:")

    sources = final_state.get(
        "sources",
        []
    )

    if len(sources) == 0:

        print(
            "No sources were returned."
        )

    else:

        for number, source in enumerate(
            sources,
            start=1
        ):

            if isinstance(
                source,
                dict
            ):

                title = source.get(
                    "title",
                    "Unknown source"
                )

                url = source.get(
                    "url",
                    ""
                )

                print(
                    f"{number}. {title}"
                )

                print(
                    f"   {url}"
                )

            else:

                print(
                    f"{number}. {source}"
                )


# Test 1:
# New verified claim

test_claim(
    "India's Chandrayaan-3 spacecraft "
    "landed near the Moon's south pole "
    "in August 2023."
)

time.sleep(5)


# Test 2:
# Similar verified claim

test_claim(
    "India launched the Aditya-L1 "
    "solar mission in 2023."
)

time.sleep(5)


# Test 3:
# Same information with different wording

test_claim(
    "India successfully launched "
    "its Aditya-L1 mission."
)

time.sleep(5)


# Test 4:
# False claim

test_claim(
    "India has won the FIFA "
    "World Cup."
)
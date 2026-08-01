from tools.vector_tool import (
    add_claim,
    search_similar_claims
)


# Add a claim to ChromaDB
add_claim(
    claim=(
        "Chandrayaan-3 successfully landed "
        "near the Moon's south pole."
    ),

    claim_id="chandrayaan_3_test",

    status="VERIFIED"
)


# Search using different wording
query = (
    "India's spacecraft landed close to "
    "the lunar south pole."
)


results = search_similar_claims(
    claim=query,
    number_of_results=3
)


print("\nCHROMADB SEMANTIC SEARCH TEST\n")

print("Search query:")

print(query)


print("\nSimilar claims found:\n")


documents = results.get(
    "documents",
    [[]]
)[0]


distances = results.get(
    "distances",
    [[]]
)[0]


for index, document in enumerate(documents):

    print(
        f"{index + 1}. {document}"
    )

    if index < len(distances):

        print(
            f"   Distance: "
            f"{distances[index]:.4f}"
        )

    print()
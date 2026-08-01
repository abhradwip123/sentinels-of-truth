import os

import chromadb


# Find the main project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


# Folder where ChromaDB stores its data
CHROMA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "chroma_db"
)


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path=CHROMA_PATH
)


# Create or load the verified claims collection
collection = client.get_or_create_collection(
    name="verified_claims"
)


def add_claim(
    claim: str,
    claim_id: str,
    status: str
):
    """
    Add a verified claim to ChromaDB.
    """

    collection.upsert(
        documents=[claim],

        ids=[claim_id],

        metadatas=[
            {
                "status": status
            }
        ]
    )


def search_similar_claims(
    claim: str,
    number_of_results: int = 3
):
    """
    Search for claims with similar meanings.
    """

    total_claims = collection.count()

    if total_claims == 0:

        return {
            "ids": [[]],
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    results_to_return = min(
        number_of_results,
        total_claims
    )

    return collection.query(
        query_texts=[claim],
        n_results=results_to_return
    )


def get_best_similar_claim(
    claim: str
):
    """
    Return the closest semantic match.
    """

    results = search_similar_claims(
        claim=claim,
        number_of_results=1
    )

    documents = results.get(
        "documents",
        [[]]
    )[0]

    distances = results.get(
        "distances",
        [[]]
    )[0]

    ids = results.get(
        "ids",
        [[]]
    )[0]

    if not documents:

        return None

    return {
        "id": ids[0],
        "claim": documents[0],
        "distance": distances[0]
    }
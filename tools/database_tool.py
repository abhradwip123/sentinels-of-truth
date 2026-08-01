import json

from database.database import get_connection


def find_exact_claim(claim: str):
    """
    Check whether the same claim already exists.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM verified_facts
        WHERE LOWER(claim) = LOWER(?)
        """,
        (claim,)
    )

    record = cursor.fetchone()

    connection.close()

    return record


def insert_verified_fact(
    claim: str,
    status: str,
    confidence: float,
    reasoning: str,
    sources: list
):
    """
    Insert a verified claim into SQLite.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO verified_facts
        (
            claim,
            verification_status,
            confidence,
            reasoning,
            sources
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            claim,
            status,
            confidence,
            reasoning,
            json.dumps(sources)
        )
    )

    connection.commit()

    connection.close()


def get_all_facts():
    """
    Get all facts from the database.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM verified_facts
        ORDER BY created_at DESC
        """
    )

    records = cursor.fetchall()

    connection.close()

    return records
def find_possible_conflict(claim: str):
    """
    Check whether a new claim may conflict
    with an existing verified fact.

    This is a simple rule-based check.
    It looks for claims with similar words
    but different numbers.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT claim
        FROM verified_facts
        """
    )

    records = cursor.fetchall()

    connection.close()

    import re

    new_numbers = re.findall(
        r"\d+",
        claim
    )

    if len(new_numbers) == 0:

        return None

    new_words = set(
        re.findall(
            r"[a-zA-Z]+",
            claim.lower()
        )
    )

    for record in records:

        existing_claim = record["claim"]

        existing_numbers = re.findall(
            r"\d+",
            existing_claim
        )

        existing_words = set(
            re.findall(
                r"[a-zA-Z]+",
                existing_claim.lower()
            )
        )

        common_words = (
            new_words &
            existing_words
        )

        # At least three common words
        # and different numbers may indicate
        # a contradiction.
        if (
            len(common_words) >= 3
            and
            new_numbers != existing_numbers
        ):

            return {
                "claim": existing_claim,

                "reason": (
                    "The new claim has similar "
                    "subject words but different "
                    "numerical information."
                )
            }

    return None
import os
import sqlite3

from database.schema import FACTS_TABLE


# Get the main project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


# Database location
DATABASE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "facts.db"
)


def get_connection():
    """
    Create and return a connection to SQLite.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Create the database table if it does not exist.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(FACTS_TABLE)

    connection.commit()

    connection.close()


def get_all_facts():
    """
    Return all verified claims stored
    in the Ground Truth database.
    """

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            claim,
            verification_status,
            confidence,
            created_at
        FROM verified_facts
        ORDER BY id DESC
        """
    )

    facts = cursor.fetchall()

    connection.close()

    return facts
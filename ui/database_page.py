import streamlit as st

from database.database import (
    initialize_database,
    get_all_facts
)


def show_database_page():

    # Create the database table
    initialize_database()

    st.title(
        "Ground Truth Database"
    )

    st.write(
        "This page shows all verified "
        "claims stored in the database."
    )

    st.markdown("---")

    facts = get_all_facts()

    if len(facts) == 0:

        st.info(
            "No verified facts are stored "
            "in the database."
        )

    else:

        st.write(
            "Total verified facts:",
            len(facts)
        )

        st.markdown(
            """
            | ID | Claim | Status | Confidence | Created At |
            |---|---|---|---|---|
            """
        )

        for fact in facts:

            fact_id = fact[0]

            claim = fact[1]

            status = fact[2]

            confidence = fact[3]

            created_at = fact[4]

            st.markdown(
                f"""
                | {fact_id} |
                {claim} |
                {status} |
                {confidence} |
                {created_at} |
                """
            )
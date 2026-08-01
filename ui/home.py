import streamlit as st

from workflow.graph import verification_graph


def show_home_page():

    # Simple student-style CSS
    st.markdown(
        """
        <style>

        /* Use a simple monospace font */
        html, body, [class*="css"] {
            font-family: "Courier New", monospace;
        }

        /* Simple page spacing */
        .block-container {
            padding-top: 30px;
            padding-left: 35px;
            padding-right: 35px;
            max-width: 100%;
        }

        /* Simple input box */
        textarea {
            border: 1px solid black !important;
            border-radius: 0px !important;
            font-family: "Courier New", monospace !important;
        }

        /* Simple button */
        .stButton > button {
            border: 1px solid black;
            border-radius: 2px;
            background-color: white;
            color: black;
            font-family: "Courier New", monospace;
            padding: 5px 12px;
        }

        .stButton > button:hover {
            background-color: #eeeeee;
            color: black;
            border: 1px solid black;
        }

        /* Simple result boxes */
        .result-box {
            border: 1px solid black;
            padding: 8px;
            margin-top: 8px;
            margin-bottom: 18px;
        }

        /* Section headings */
        .blue-heading {
            color: #1d3d8f;
            font-weight: bold;
            font-size: 20px;
        }

        .red-heading {
            color: #c62828;
            font-weight: bold;
            font-size: 20px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    # Header
    st.markdown(
    """
    <h1 style="
        font-size: 32px;
        font-family: 'Courier New', monospace;
        margin-bottom: 10px;
    ">
        Sentinels of Truth
    </h1>
    """,
    unsafe_allow_html=True
)

    st.write(
        "A multi-agent system for verifying news claims "
        "and maintaining a Ground Truth database."
    )

    st.divider()

    # Claim input
    st.markdown(
        '<p class="blue-heading">'
        'Enter a news claim:'
        '</p>',
        unsafe_allow_html=True
    )

    claim = st.text_area(
        label="",
        height=110,
        placeholder="Enter a claim here..."
    )

    verify_button = st.button(
        "Verify Claim"
    )

    st.divider()

    # Run the system
    if verify_button:

        if not claim.strip():

            st.warning(
                "Please enter a claim."
            )

            return

        with st.spinner(
            "Agent Alpha is checking the claim..."
        ):

            try:

                final_state = (
                    verification_graph.invoke(
                        {
                            "claim": claim
                        }
                    )
                )

            except Exception as error:

                st.error(
                    f"Error: {error}"
                )

                return

        # Get result values
        status = final_state.get(
            "verification_status",
            "UNCERTAIN"
        )

        confidence = final_state.get(
            "confidence",
            0.0
        )

        database_action = final_state.get(
            "database_action",
            "NOT_AVAILABLE"
        )

        database_message = final_state.get(
            "database_message",
            "No database message available."
        )

        reasoning = final_state.get(
            "reasoning",
            "No reasoning available."
        )

        sources = final_state.get(
            "sources",
            []
        )

        conflicting_claim = final_state.get(
            "conflicting_claim"
        )

        conflict_reason = final_state.get(
            "conflict_reason"
        )

        # Verification heading
        st.markdown(
            '<p class="red-heading">'
            'Verification Result'
            '</p>',
            unsafe_allow_html=True
        )

        # Result box
        result_html = f"""
        <div class="result-box">

        Claim Status:
        <b>{status}</b>

        <br>

        Confidence:
        {confidence:.4f}

        <br>

        Database Action:
        {database_action}

        <br>

        Database Message:
        {database_message}
        """

        # Show contradiction details only when available
        if conflicting_claim:

            result_html += f"""
            <br>

            Conflicting Claim:
            {conflicting_claim}
            """

        if conflict_reason:

            result_html += f"""
            <br>

            Conflict Reason:
            {conflict_reason}
            """

        result_html += """
        </div>
        """

        st.markdown(
            result_html,
            unsafe_allow_html=True
        )

        # Reasoning
        st.markdown(
            '<p class="blue-heading">'
            'Reasoning:'
            '</p>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="result-box">
            {reasoning}
            </div>
            """,
            unsafe_allow_html=True
        )

        # Sources
        st.markdown(
            '<p class="blue-heading">'
            'Sources:'
            '</p>',
            unsafe_allow_html=True
        )

        source_html = (
            '<div class="result-box">'
        )

        if sources:

            source_html += "<ul>"

            for source in sources:

                # If source is a dictionary
                if isinstance(
                    source,
                    dict
                ):

                    title = source.get(
                        "title",
                        "Source"
                    )

                    url = source.get(
                        "url",
                        ""
                    )

                    if url:

                        source_html += (
                            f'<li>'
                            f'<a href="{url}" '
                            f'target="_blank">'
                            f'{title}'
                            f'</a>'
                            f'</li>'
                        )

                    else:

                        source_html += (
                            f'<li>{title}</li>'
                        )

                # If source is a string
                else:

                    source_html += (
                        f'<li>{source}</li>'
                    )

            source_html += "</ul>"

        else:

            source_html += (
                "No sources were found."
            )

        source_html += "</div>"

        st.markdown(
            source_html,
            unsafe_allow_html=True
        )
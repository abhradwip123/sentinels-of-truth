from utils.logger import get_logger


logger = get_logger(
    "SentinelsOfTruth"
)

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from workflow.state import (
    VerificationState
)

from agents.alpha import (
    investigate_claim
)

from agents.beta import (
    archive_report
)


def alpha_node(state):

    logger.info(
        "Agent Alpha started investigating "
        "the claim."
    )

    report = investigate_claim(
        state
    )

    logger.info(
        "Agent Alpha completed the "
        "verification."
    )

    return report


def beta_node(state):

    logger.info(
        "Agent Beta started checking "
        "the Ground Truth database."
    )

    result = archive_report(
        state
    )

    logger.info(
        "Agent Beta completed the "
        "database decision: %s",
        result.get(
            "database_action"
        )
    )

    return result


def create_workflow():
    """
    Create the LangGraph workflow.
    """

    graph = StateGraph(
        VerificationState
    )

    # Add Agent Alpha
    graph.add_node(
        "investigator",
        alpha_node
    )

    # Add Agent Beta
    graph.add_node(
        "archivist",
        beta_node
    )

    # Define the execution order
    graph.add_edge(
        START,
        "investigator"
    )

    graph.add_edge(
        "investigator",
        "archivist"
    )

    graph.add_edge(
        "archivist",
        END
    )

    # Compile and return the graph
    return graph.compile()


# Create the final workflow
verification_graph = create_workflow()
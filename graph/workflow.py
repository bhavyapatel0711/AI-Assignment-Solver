from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph
from graph.state import AssignmentState
from agents.pdf_reader import pdf_reader_agent
from agents.solver import solver_agent
from agents.reviewer import reviewer_agent
from agents.supervisor import supervisor_agent
from agents.partial_solver import partial_solver_agent
from agents.merge_solutions import merge_solutions_agent

def increment_retries_node(state: AssignmentState) -> dict:
    current_retries = state.get("retries", 0)
    return {"retries": current_retries + 1}

def build_workflow() -> CompiledStateGraph:
    # Initialize the graph with the shared state schema
    workflow = StateGraph(AssignmentState)

    # Register all nodes in the workflow
    workflow.add_node("pdf_reader", pdf_reader_agent)
    workflow.add_node("solver", solver_agent)
    workflow.add_node("reviewer", reviewer_agent)
    workflow.add_node("increment_retries", increment_retries_node)
    workflow.add_node("partial_solver", partial_solver_agent)
    workflow.add_node("merge_solutions", merge_solutions_agent)

    # Define the initial sequence of the workflow
    workflow.add_edge(START, "pdf_reader")
    workflow.add_edge("pdf_reader", "solver")
    workflow.add_edge("solver", "reviewer")

    # conditional routing after the reviewer node
    # The supervisor_agent returns either "partial_solver" or "end" based on review_status and retries
    workflow.add_conditional_edges(
        "reviewer",
        supervisor_agent,
        {
            "partial_solver": "partial_solver",
            "end": END
        }
    )

    # Route from the partial solver to merge solutions
    workflow.add_edge("partial_solver", "merge_solutions")
    
    # Route from merge solutions to increment retries
    workflow.add_edge("merge_solutions", "increment_retries")

    # Route from the increment node back to the reviewer
    workflow.add_edge("increment_retries", "reviewer")

    # Compile the graph
    return workflow.compile()

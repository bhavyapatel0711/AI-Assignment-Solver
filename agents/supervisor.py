from graph.state import AssignmentState

# Define the maximum number of times the solver is allowed to retry after rejection
MAX_RETRIES = 5

def supervisor_agent(state: AssignmentState) -> str:
    
    review_status = state.get("review_status")
    
    if review_status == "APPROVED":
        return "end"

    if review_status == "REJECTED":
        current_retries = state.get("retries", 0)

        if current_retries < MAX_RETRIES:
            return "partial_solver"

        return "end"

    raise ValueError(f"Invalid or missing 'review_status' in state: {review_status}")

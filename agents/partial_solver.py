import json
from langchain_core.messages import SystemMessage, HumanMessage
from graph.state import AssignmentState
from utils.llm import llm
from prompts.partial_solver_prompt import PARTIAL_SOLVER_PROMPT

def partial_solver_agent(state: AssignmentState) -> AssignmentState:
    questions = state.get("questions")
    failed_questions = state.get("failed_questions", [])
    review_feedback = state.get("review_feedback", {})
    
    print(f"Partial Solver Attempt: {state.get('retries', 0)}")
    
    if not questions:
        raise ValueError("The 'questions' field is missing or empty in the state.")
        
    if not failed_questions:
        print("No failed questions to partially solve.")
        return {"partial_solutions": ""}

    try:
        # Prepare messages for the LLM
        human_content = f"""
        Original Questions:
        {questions}
        
        Failed Questions that need re-solving:
        {json.dumps(failed_questions)}
        
        Feedback from Reviewer:
        {json.dumps(review_feedback, indent=2)}
        """

        messages = [
            SystemMessage(content=PARTIAL_SOLVER_PROMPT),
            HumanMessage(content=human_content)
        ]
        
        # Invoke the LLM to generate partial solutions
        response = llm.invoke(messages)

        partial_solution = response.content.strip()

        print("\n")
        print("PARTIAL SOLUTION LENGTH:", len(partial_solution))
        print("\n")

        if not partial_solution:
            print("WARNING: Empty partial solution returned.")
            return {"partial_solutions": ""}

        return {
            "partial_solutions": partial_solution
        }
    except ValueError as e:
        raise RuntimeError(f"Error processing questions in partial solver: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Unexpected error in partial_solver_agent: {e}") from e

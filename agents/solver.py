from langchain_core.messages import SystemMessage, HumanMessage

from graph.state import AssignmentState
from utils.llm import llm
from prompts.solver_prompt import SOLVER_PROMPT


def solver_agent(state: AssignmentState) -> AssignmentState:
    questions = state.get("questions")
    print(f"Solver Attempt: {state.get('retries', 0)}")
    
    if not questions:
        raise ValueError("The 'questions' field is missing or empty in the state.")

    try:
        #  Prepare messages for the LLM
        if state.get("review_feedback"):
            human_content = f"""
        Questions:
        {questions}

        The previous solution was rejected by the Reviewer Agent.

        Reviewer Feedback:
        {state['review_feedback']}

        Generate a new and improved solution by fixing every issue mentioned above.
        Do not repeat previous mistakes.
        """
        else:
            human_content = questions

        messages = [
            SystemMessage(content=SOLVER_PROMPT),
            HumanMessage(content=human_content)
        ]
        
        #  Invoke the LLM to generate solutions
        response = llm.invoke(messages)

        solution = response.content.strip()

        print("\n")
        print("SOLUTION LENGTH:", len(solution))
        print("\n")

        # If the retry produced no output, keep the previous solution
        if not solution:
            print("WARNING: Empty solution returned. Keeping previous solution.")

            return {
                "solutions": state["solutions"],
                "review_status": state.get("review_status", "REJECTED"),
                "review_feedback": state.get("review_feedback", "")
            }

        return {
            "solutions": solution
        }
    except ValueError as e:
        raise RuntimeError(f"Error processing questions: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Unexpected error in solver_agent: {e}") from e

    return state

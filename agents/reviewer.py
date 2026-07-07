from langchain_core.messages import SystemMessage, HumanMessage
from graph.state import AssignmentState
from utils.llm import llm
from prompts.reviewer_prompt import REVIEWER_PROMPT


def reviewer_agent(state: AssignmentState) -> AssignmentState:
    questions = state.get("questions", "").strip()
    solutions = state.get("solutions", "").strip()

    print("Questions present:", bool(questions))
    print("Solutions present:", bool(solutions))
    print("Questions length:", len(questions) if questions else 0)
    print("Solutions length:", len(solutions) if solutions else 0)
    print("\n")

    if not questions:
        raise ValueError("Questions are missing.")

    if not solutions:
        raise ValueError("Solver returned an empty solution.")

    try:
        human_content = (
            f" ORIGINAL QUESTIONS \n{questions}\n\n"
            f" GENERATED SOLUTIONS\n{solutions}"
        )

        messages = [
            SystemMessage(content=REVIEWER_PROMPT),
            HumanMessage(content=human_content)
        ]
        
        #  Invoke the LLM to review the solutions
        response = llm.invoke(messages)
        review_result = response.content.strip()
        
        # Parse the JSON response
        import json
        import re
        
        # Try to extract json if the LLM wrapped it in markdown or outputted extra text
        json_match = re.search(r'\{.*\}', review_result, re.DOTALL)
        if json_match:
            review_json = json.loads(json_match.group(0))
        else:
            review_json = json.loads(review_result)
            
        state["review_status"] = review_json.get("review_status", "REJECTED")
        state["review_feedback"] = review_json.get("review_feedback", {})
        state["failed_questions"] = review_json.get("failed_questions", [])
        
    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON from reviewer: {e}")
        state["review_status"] = "REJECTED"
        state["review_feedback"] = {"error": f"Reviewer returned invalid JSON: {review_result}"}
        state["failed_questions"] = []
    except ValueError:
        raise
    except Exception as e:
        raise RuntimeError(f"Unexpected error in reviewer_agent: {e}") from e

    return state

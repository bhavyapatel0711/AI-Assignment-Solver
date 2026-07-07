from langchain_core.messages import SystemMessage, HumanMessage
from graph.state import AssignmentState
from utils.llm import llm
from prompts.merge_solutions_prompt import MERGE_SOLUTIONS_PROMPT

def merge_solutions_agent(state: AssignmentState) -> AssignmentState:
    original_solutions = state.get("solutions")
    partial_solutions = state.get("partial_solutions")
    
    if not original_solutions:
        print("No original solutions found to merge into.")
        return {"solutions": partial_solutions} if partial_solutions else {}
        
    if not partial_solutions:
        print("No partial solutions found to merge. Keeping original.")
        return {"solutions": original_solutions}

    try:
        # Prepare messages for the LLM
        human_content = f"""
        ORIGINAL SOLUTIONS:
        {original_solutions}
        
        PARTIAL SOLUTIONS (To be merged in):
        {partial_solutions}
        """

        messages = [
            SystemMessage(content=MERGE_SOLUTIONS_PROMPT),
            HumanMessage(content=human_content)
        ]
        
        # Invoke the LLM to merge solutions
        response = llm.invoke(messages)

        merged_solution = response.content.strip()

        if not merged_solution:
            print("WARNING: Empty merged solution returned. Keeping original.")
            return {"solutions": original_solutions}

        return {
            "solutions": merged_solution
        }
    except Exception as e:
        raise RuntimeError(f"Unexpected error in merge_solutions_agent: {e}") from e

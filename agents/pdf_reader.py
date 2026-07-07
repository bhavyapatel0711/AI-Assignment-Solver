from langchain_core.messages import SystemMessage, HumanMessage

from graph.state import AssignmentState
from utils.pdf_loader import extract_text_from_pdf
from utils.llm import llm
from prompts.reader_prompt import READER_PROMPT


def pdf_reader_agent(state: AssignmentState) -> AssignmentState:
    
    pdf_path = state.get("pdf_path")
    
    if not pdf_path:
        raise ValueError("The 'pdf_path' field is missing or empty in the state.")

    try:
        # Extract the raw text from the PDF
        extracted_text = extract_text_from_pdf(pdf_path)
        state["extracted_text"] = extracted_text
        
        # Prepare messages for the LLM
        human_content = f"""
        The text below is the COMPLETE document extracted from the uploaded PDF.

        The document begins after the BEGIN marker and ends after the END marker.

        IMPORTANT RULES:

        - Do NOT generate new questions.
        - Do NOT continue numbering.
        - Do NOT assume missing pages.
        - Extract ONLY what exists between BEGIN DOCUMENT and END DOCUMENT.
        - If there are only 3 questions, return only 3 questions.
        - If there are 20 questions, return all 20 questions.
        - Never invent or complete an assignment.

        BEGIN DOCUMENT 

        {extracted_text}

        END DOCUMENT
        """

        messages = [
            SystemMessage(content=READER_PROMPT),
            HumanMessage(content=human_content)
        ]
        
        #  Invoke the LLM to identify and structure questions
        response = llm.invoke(messages)
       
        # print("RESPONSE:")
        # print(response)
        print("\n")
        print(response.content)
        print("\n")
        state["questions"] = response.content
        print("Questions length:", len(state["questions"]))

        questions = response.content.strip()

        # Reject obvious hallucinations
        if len(questions) > len(extracted_text) * 1.5:
            raise RuntimeError(
                "Reader Agent appears to have generated content not present in the PDF."
            )

        state["questions"] = questions

    except (FileNotFoundError, ValueError):
        raise
    except Exception as e:
        raise RuntimeError(f"Unexpected error in pdf_reader_agent: {e}") from e

    return state

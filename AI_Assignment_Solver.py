import os
import uuid
import re
import streamlit as st
from graph.workflow import build_workflow
from graph.state import AssignmentState

OUTPUTS_DIR = "outputs"

def save_uploaded_file(uploaded_file) -> str:
    if not os.path.exists(OUTPUTS_DIR):
        os.makedirs(OUTPUTS_DIR)
        
    file_path = os.path.join(
        OUTPUTS_DIR,
        f"{uuid.uuid4()}_{uploaded_file.name}" )
        
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    return file_path


def render_solution(text: str) -> None:
    if not text:
        st.markdown("No solutions generated.")
        return
        
    pattern = r'(\$\$.*?\$\$|\\\[.*?\\\])'
    parts = re.split(pattern, text, flags=re.DOTALL)
    
    for part in parts:
        if not part:
            continue
        if part.startswith("$$") and part.endswith("$$"):
            st.latex(part[2:-2].strip())
        elif part.startswith(r"\[") and part.endswith(r"\]"):
            st.latex(part[2:-2].strip())
        else:
            st.markdown(part)


def main():
    
    st.set_page_config(page_title="AI Assignment Solver", layout="wide")
    
    st.title("AI Assignment Solver")
    st.markdown("""
    Welcome! Upload an assignment PDF below. Our multi-agent workflow will:
    1. **Read & Extract** all questions.
    2. **Solve** them step-by-step.
    3. **Generate** detailed solutions.
    """)
    
    st.divider()

    # File uploader allowing only PDFs
    uploaded_file = st.file_uploader("Upload your assignment (PDF only)", type=["pdf"])
    
    if uploaded_file is not None:
        if st.button("Solve Assignment", type="primary"):
            with st.spinner("Executing multi-agent workflow... Please wait."):
                try:
                    pdf_path = save_uploaded_file(uploaded_file)
                    
                    # 2. Initialize the LangGraph state
                    initial_state: AssignmentState = {
                        "pdf_path": pdf_path,
                        "extracted_text": "",
                        "questions": "",
                        "solutions": "",
                        "review_status": "",
                        "review_feedback": "",
                        "retries": 0
                    }
                    
                    # 3. Build and execute workflow
                    workflow = build_workflow()
                    final_state = workflow.invoke(initial_state)
                    
                    # 4. Display results
                    st.success("Workflow finished successfully!")
                    
                    status = final_state.get("review_status", "UNKNOWN")
                    
                    if status == "APPROVED":
                        st.subheader("Extracted Questions")
                        with st.expander("View Original Questions", expanded=True):
                            st.markdown(final_state.get("questions", "No questions found."))

                        render_solution(final_state.get("solutions", ""))
                        
                    elif status == "REJECTED":
                        st.error("Unable to generate an approved solution after the maximum retry attempts.")
                        
                        # Render Extracted Questions
                        st.subheader("Extracted Questions")
                        with st.expander("View Original Questions", expanded=True):
                            st.markdown(final_state.get("questions", "No questions found."))
                            
                        # Render Latest Solution (Rejected)
                        st.subheader("Latest Generated Solution (Rejected)")
                        render_solution(final_state.get("solutions", ""))
                        
                        # Render Reviewer Feedback
                        st.subheader("Reviewer Feedback")
                        st.warning(final_state.get("review_feedback", "No specific feedback provided."))
                        
                except Exception as e:
                    # Catch and display any errors that occur during processing
                    st.error(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()
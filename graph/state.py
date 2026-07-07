from typing import List, Dict, Any
from typing_extensions import TypedDict

class AssignmentState(TypedDict):
    pdf_path: str
    extracted_text: str
    questions: str
    solutions: str
    review_status: str
    review_feedback: Dict[str, str]
    failed_questions: List[int]
    partial_solutions: str
    retries: int

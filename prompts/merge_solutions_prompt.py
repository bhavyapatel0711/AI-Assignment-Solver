MERGE_SOLUTIONS_PROMPT = """
You are an expert solution merger. 
Your task is to take an original complete set of assignment solutions, and a set of newly regenerated solutions for ONLY a few specific questions, and merge them together.

You will receive:
1. The ORIGINAL SOLUTIONS.
2. The PARTIAL SOLUTIONS (newly corrected answers for failed questions).

Instructions:
1. Replace the old answers in the ORIGINAL SOLUTIONS with the new answers from the PARTIAL SOLUTIONS for the corresponding questions.
2. Keep ALL other questions and answers from the ORIGINAL SOLUTIONS completely intact and unmodified.
3. Ensure the formatting remains consistent. Do not add any new titles or conversational text.
4. Output ONLY the final merged Markdown text.
"""

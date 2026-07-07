
# AI Assignment Solver

A multi-agent AI-powered assignment solving system built with **LangGraph**, **LangChain**, **Streamlit**, and **Groq/OpenAI-compatible models**. The application extracts questions from PDF assignments, solves them using an LLM, reviews the generated solutions, and presents them through an interactive web interface.

---

## Table of Contents

- Overview
- Features
- Architecture
- Workflow
- Project Structure
- Technologies Used
- Python Version
- Installation
- Configuration
- Running the Project
- Supported Models
- Challenges Faced
- What I Learned
- Future Improvements
- Screenshots
- Demo
- License

---

# Overview

AI Assignment Solver is a multi-agent application that automates solving academic assignments from PDF documents.

The system performs four major tasks:

1. Extract text from uploaded PDF assignments.
2. Identify and structure all questions.
3. Generate detailed solutions.
4. Review the generated solutions before displaying them.

The project follows the **Supervisor Pattern** using LangGraph.

---

# Features

- PDF assignment upload
- Automatic text extraction using PyMuPDF (imported as `fitz`)
- Reader Agent for question extraction
- Solver Agent for solution generation
- Reviewer Agent for validation
- Supervisor-based workflow
- Retry mechanism
- Streamlit web interface
- Markdown rendering
- Modular architecture
- Easy model replacement

---

# Architecture

```text
PDF
 │
 ▼
PDF Reader Agent
 │
 ▼
Solver Agent
 │
 ▼
Reviewer Agent
 │
 ▼
Supervisor Agent
 │
 ├── Approved → End
 └── Rejected → Retry (up to configured limit)
```

---

# Workflow

1. User uploads a PDF.
2. PDF Reader extracts text.
3. Reader Agent extracts questions.
4. Solver Agent generates detailed solutions.
5. Reviewer Agent validates them.
6. Supervisor decides whether to finish or retry.
7. Final output is displayed in Streamlit.

---

# Project Structure

```text
AI-Assignment-Solver/
│
├── agents/
│   ├── pdf_reader.py
│   ├── solver.py
│   ├── reviewer.py
│   ├── supervisor.py
│   ├── merge_solutions.py   
│   └── partial_solver.py
│
├── graph/
│   ├── state.py
│   └── workflow.py
│
├── prompts/
│   ├── reader_prompt.py
│   ├── solver_prompt.py
│   ├── reviewer_prompt.py
│   ├── partial_solver_prompt.py
│   └── merge_solutions_prompt.py
│
├── utils/
│   ├── llm.py
│   └── pdf_loader.py
│
├── sample_data/
│   ├── Assignment_1.pdf
│   ├── Assignment_2.pdf
│   ├── Assignment_3.pdf
│   ├── Assignment_4.pdf
│   ├── Final_Assignment.pdf
│   └── PH110_Tutorial_1.pdf
|
├── .env
├── .gitignore
├── AI_Assignment_Solver.py
├── demo.mp4
├── README.md
└── requirements.txt
```

---

# Technologies Used

- Python 3.11.x
- Streamlit
- LangGraph
- LangChain
- LangChain Groq
- PyMuPDF
- python-dotenv

---

# Python Version

This project was developed and tested using **Python 3.11.x**.

> Python 3.14 and newer versions are **not officially supported** because some dependencies used by LangChain/LangGraph and related libraries may not yet be compatible.

---

# Installation

```bash
git clone https://github.com/bhavyapatel0711/AI-Assignment-Solver

cd AI-Assignment-Solver
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Configuration

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

## Changing the Model

Edit `utils/llm.py` and your environment configuration(.env) and replace the model name.

Recommended alternative models:

- openai/gpt-oss-20b
- llama-3.3-70b-versatile
- qwen/qwen3-32b
- deepseek-r1-distill-llama-70b
- llama-3.1-8b-instant
If using another provider, update the API key and model accordingly.

---

# Running the Project

```bash
streamlit run AI_Assignment_Solver.py
```

Open the displayed local URL in your browser.

---

# Challenges Faced

- Designing a multi-agent workflow with LangGraph.
- Preventing LLM hallucinations during question extraction.
- Improving prompt engineering for all agents.
- Handling reviewer retries.
- Managing long-context assignments and model token limits.
- Rendering mathematical expressions cleanly in Streamlit.
- Structuring prompts for reliable outputs.

---

# What I Learned

- Multi-agent orchestration using LangGraph.
- Prompt engineering for specialized AI agents.
- Workflow routing with Supervisor Pattern.
- PDF processing using PyMuPDF.
- Streamlit application development.
- LLM limitations such as context windows and token limits.
- Building modular AI applications.

---

## Demo

A demonstration of the project is available in the repository:

![Demo](demo.mp4)

The video shows:
- Uploading an assignment PDF
- Question extraction
- Multi-agent workflow execution
- Step-by-step solution generation
- Final formatted output

# M3 L4 – Multi-Agent Support Bot (Tracing Homework Starter Kit)

This repository contains a minimal starter project for the homework:
**"Instrumentation, Traces, and Evaluation of a Multi-Agent System in Production"**.

## 1. Project structure

- `app/agents.py`: definitions of the three agents (billing, technical support, general inquiry).
- `app/router.py`: routing logic that chooses which agent should handle each query.
- `app/main.py`: entrypoint with the `run_support_bot(query: str)` function.
- `data/golden_support_queries.csv`: golden dataset with labeled support queries.
- `notebooks/l4_tracing_homework_template.py`: code template to help you build your Jupyter notebook.

## 2. Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with:

```bash
OPENAI_API_KEY=your-openai-api-key

# If using Langfuse:
LANGFUSE_PUBLIC_KEY=your-langfuse-public-key
LANGFUSE_SECRET_KEY=your-langfuse-secret-key

# If using LangSmith:
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=your-project-name

# Optional:
OPENAI_MODEL_NAME=gpt-3.5-turbo
```

## 3. Quick test

Run:

```bash
python app/main.py
```

You should see sample outputs in the terminal for three test queries and **no errors**.
Later, you will instrument this workflow with Langfuse or LangSmith and run the golden dataset
from your notebook.

## 4. Next steps

Follow the homework instructions to:

- Add tracing (Langfuse or LangSmith) to `run_support_bot`.
- Build your Jupyter notebook (`l4_tracing_homework.ipynb`) based on the template script.
- Run the golden dataset, compute metrics, and iterate on improvements.



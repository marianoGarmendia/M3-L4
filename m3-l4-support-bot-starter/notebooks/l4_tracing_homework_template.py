# Cell 1 – Imports and configuration
import os
import pandas as pd

from dotenv import load_dotenv

# If using Langfuse:
# from langfuse import Langfuse

# If using LangSmith:
# from langsmith import trace

from app.main import run_support_bot

load_dotenv()

# Cell 2 – Load golden dataset
golden_path = "data/golden_support_queries.csv"
golden_df = pd.read_csv(golden_path)
golden_df.head()

# Cell 3 – Run golden dataset through the bot (no tracing yet, or minimal tracing)
results = []

for _, row in golden_df.iterrows():
    query = row["query"]
    expected_agent = row["expected_agent"]
    out = run_support_bot(query)

    results.append(
        {
            "id": row["id"],
            "query": query,
            "expected_agent": expected_agent,
            "predicted_agent": out["selected_agent"],
            "predicted_answer": out["answer"],
            # "trace_id": out.get("trace_id"),  # to be filled after tracing integration
        }
    )

results_df = pd.DataFrame(results)
results_df.head()

# Cell 4 – Compute basic metrics (routing accuracy, non-empty responses)
routing_accuracy = (results_df["expected_agent"] == results_df["predicted_agent"]).mean()
non_empty_rate = (results_df["predicted_answer"].str.len() > 20).mean()

print("Routing accuracy:", routing_accuracy)
print("Non-empty answer rate:", non_empty_rate)

# TODO: add latency metric once integrated with tracing tool.

# Cell 5 – Identify failure cases
misrouted = results_df[results_df["expected_agent"] != results_df["predicted_agent"]]
empty_like = results_df[results_df["predicted_answer"].str.len() <= 20]

print("Misrouted cases:\n", misrouted.head())
print("Possibly empty/generic cases:\n", empty_like.head())

# Cell 6 – (to be completed by the student)
# - Integrate Langfuse or LangSmith in app/main.py and/or app/agents.py / app/router.py
# - Add trace_id to the results
# - Re-run evaluation and add before/after comparison



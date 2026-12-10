# AI Data Analyst Agent

A portfolio prototype for natural-language analytics over CSV and Excel files. The free baseline routes supported English questions to deterministic pandas operations. No paid API or arbitrary generated code execution is required.

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Try the synthetic sample in `sample.csv`. Supported questions include `total revenue`, `average revenue`, `revenue by product`, `top revenue by product`, `row count` and `missing values`.

This is a constrained rule-based analytics assistant, not a general-purpose LLM agent. Unsupported questions are rejected. Use synthetic or non-sensitive data only.

## Tests

```bash
python -m pytest -q
```

## Optional local LLM

Install Ollama locally, run `ollama pull qwen2.5:1.5b`, and start the Ollama service. Enable the local LLM checkbox in Streamlit. The model translates questions into supported commands; pandas performs the calculations. Only column names and the question are sent to the local model, not dataset rows. No generated Python or SQL is executed. The local LLM integration has not yet been live-tested.

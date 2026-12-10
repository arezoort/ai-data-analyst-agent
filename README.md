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

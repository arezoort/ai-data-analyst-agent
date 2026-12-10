import pandas as pd

def analyze(df, question):
    q = question.lower().strip().rstrip("?")
    if q == "row count":
        return {"answer": str(len(df)), "table": None}
    if q == "missing values":
        return {"answer": f"{int(df.isna().sum().sum())} missing cells",
                "table": df.isna().sum().rename("missing").to_frame()}
    for operation in ("total", "average", "top"):
        if q.startswith(operation + " "):
            rest = q[len(operation)+1:]
            break
    else:
        operation, rest = "total", q
        if " by " not in rest:
            raise ValueError("Unsupported question.")
    metric, _, group = rest.partition(" by ")
    columns = {str(c).lower(): c for c in df.columns}
    if metric not in columns or not pd.api.types.is_numeric_dtype(df[columns[metric]]):
        raise ValueError("Choose a numeric column.")
    col = columns[metric]
    if group:
        if group not in columns or group == metric:
            raise ValueError("Choose a different grouping column.")
        grouped = df.groupby(columns[group], dropna=False)[col]
        values = grouped.mean() if operation == "average" else grouped.sum(min_count=1)
        values = values.sort_values(ascending=False)
        if operation == "top":
            values = values.head(5)
        return {"answer": f"{operation.title()} {metric} by {group}", "table": values.to_frame()}
    if operation == "top":
        raise ValueError("Specify a grouping column.")
    value = df[col].mean() if operation == "average" else df[col].sum(min_count=1)
    return {"answer": f"{operation.title()} {metric}: {value:,.2f}", "table": None}

import pandas as pd
import pytest
from analytics import analyze

df = pd.DataFrame({"product": ["A", "B", "A"], "revenue": [10, 20, 30]})

def test_total():
    assert analyze(df, "total revenue")["answer"] == "Total revenue: 60.00"

def test_group():
    assert analyze(df, "revenue by product")["table"].loc["A", "revenue"] == 40

def test_average():
    assert analyze(df, "average revenue")["answer"] == "Average revenue: 20.00"

def test_count():
    assert analyze(df, "row count")["answer"] == "3"

def test_reject():
    with pytest.raises(ValueError):
        analyze(df, "delete all data")

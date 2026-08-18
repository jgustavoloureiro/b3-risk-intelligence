from __future__ import annotations
import pandas as pd

def quality_report(df: pd.DataFrame, required: list[str], unique_key: str|None=None) -> dict:
    total=max(len(df),1)
    completeness=1-df[required].isna().any(axis=1).sum()/total
    uniqueness=1.0 if not unique_key else 1-df.duplicated(unique_key).sum()/total
    return {"rows":len(df),"completeness_pct":round(completeness*100,2),"uniqueness_pct":round(uniqueness*100,2)}

def referential_integrity(fact: pd.DataFrame, dim: pd.DataFrame, fact_key: str, dim_key: str) -> float:
    valid=fact[fact_key].isin(set(dim[dim_key].dropna()))
    return round(valid.mean()*100,2)

"""Risk/KRI engine - demonstrative project with synthetic data only."""
from __future__ import annotations
import pandas as pd
import numpy as np

STATUS_ORDER = {"Verde": 0, "Âmbar": 1, "Vermelho": 2}

def classify_kri(value: float, direction: str, green_threshold: float, amber_threshold: float) -> str:
    if direction == "max":
        if value <= green_threshold: return "Verde"
        if value <= amber_threshold: return "Âmbar"
        return "Vermelho"
    if value >= green_threshold: return "Verde"
    if value >= amber_threshold: return "Âmbar"
    return "Vermelho"

def exposure_score(value: float, direction: str, green_threshold: float, amber_threshold: float) -> float:
    """Normalize heterogeneous KRIs to 0-100, where higher = more exposure."""
    if direction == "max":
        if value <= green_threshold:
            raw = 20 * value / max(green_threshold, 1e-9)
        elif value <= amber_threshold:
            raw = 20 + 40 * (value-green_threshold) / max(amber_threshold-green_threshold, 1e-9)
        else:
            raw = 60 + 40 * (value-amber_threshold) / max(abs(amber_threshold)*.7, 1)
    else:
        if value >= green_threshold:
            raw = 20 * max(0, 1-(value-green_threshold)/max(abs(green_threshold)*.1,1))
        elif value >= amber_threshold:
            raw = 20 + 40 * (green_threshold-value) / max(green_threshold-amber_threshold, 1e-9)
        else:
            raw = 60 + 40 * (amber_threshold-value) / max(abs(amber_threshold)*.15,1)
    return float(np.clip(raw,0,100))

def calculate_portfolio_score(kri_df: pd.DataFrame) -> pd.DataFrame:
    df=kri_df.copy()
    df["exposure_score"] = df.apply(lambda r: exposure_score(r.value,r.direction,r.green_threshold,r.amber_threshold),axis=1)
    out=(df.groupby("period").apply(lambda g: pd.Series({
        "risk_score": np.average(g.exposure_score,weights=g.weight),
        "appetite_breaches": (g.status!="Verde").sum(),
        "critical_breaches": (g.status=="Vermelho").sum()}), include_groups=False).reset_index())
    return out

def rolling_early_warning(kri_df: pd.DataFrame, window: int=6, z_limit: float=1.5) -> pd.DataFrame:
    """Simple, interpretable early-warning flag based on rolling z-score."""
    df=kri_df.sort_values(["kri_id","period"]).copy()
    grp=df.groupby("kri_id")["value"]
    df["rolling_mean"]=grp.transform(lambda s:s.rolling(window,min_periods=3).mean())
    df["rolling_std"]=grp.transform(lambda s:s.rolling(window,min_periods=3).std()).replace(0,np.nan)
    df["z_score"]=(df["value"]-df["rolling_mean"])/df["rolling_std"]
    df["early_warning"]=df["z_score"].abs()>=z_limit
    return df
